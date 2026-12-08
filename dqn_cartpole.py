import gymnasium as gym
import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
import matplotlib.pyplot as plt
from collections import deque
import random
from tqdm import tqdm

# ====================== HYPERPARAMETERS ======================
SEED = 42
torch.manual_seed(SEED)
np.random.seed(SEED)
random.seed(SEED)

ENV_NAME = "CartPole-v1"
EPISODES = 800
BATCH_SIZE = 64
BUFFER_SIZE = 10000
GAMMA = 0.99
EPS_START = 1.0
EPS_END = 0.01
EPS_DECAY = 0.997
LR = 5e-4
TARGET_UPDATE = 10
HIDDEN_SIZE = 128

# ====================== REPLAY BUFFER ======================
class ReplayBuffer:
    def __init__(self, capacity):
        self.buffer = deque(maxlen=capacity)

    def push(self, state, action, reward, next_state, done):
        self.buffer.append((state, action, reward, next_state, done))

    def sample(self, batch_size):
        batch = random.sample(self.buffer, batch_size)
        return tuple(np.array(x, dtype=np.float32 if i != 1 else np.int64)
                     for i, x in enumerate(zip(*batch)))

    def __len__(self):
        return len(self.buffer)

# ====================== Q NETWORK ======================
class DQN(nn.Module):
    def __init__(self, input_dim, output_dim):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(input_dim, HIDDEN_SIZE),
            nn.ReLU(),
            nn.Linear(HIDDEN_SIZE, HIDDEN_SIZE),
            nn.ReLU(),
            nn.Linear(HIDDEN_SIZE, output_dim)
        )

    def forward(self, x):
        return self.net(x)

# ====================== AGENT ======================
class DQNAgent:
    def __init__(self, state_dim, action_dim):
        self.policy_net = DQN(state_dim, action_dim)
        self.target_net = DQN(state_dim, action_dim)
        self.target_net.load_state_dict(self.policy_net.state_dict())
        self.target_net.eval()
        self.optimizer = optim.Adam(self.policy_net.parameters(), lr=LR)
        self.memory = ReplayBuffer(BUFFER_SIZE)
        self.epsilon = EPS_START

    def select_action(self, state):
        if random.random() < self.epsilon:
            return random.randrange(2)
        state_tensor = torch.FloatTensor(state).unsqueeze(0)
        with torch.no_grad():
            return self.policy_net(state_tensor).max(1)[1].item()

    def optimize_model(self):
        if len(self.memory) < BATCH_SIZE:
            return None
        states, actions, rewards, next_states, dones = self.memory.sample(BATCH_SIZE)

        states      = torch.FloatTensor(states)
        actions     = torch.LongTensor(actions).unsqueeze(1)
        rewards     = torch.FloatTensor(rewards)
        next_states = torch.FloatTensor(next_states)
        dones       = torch.FloatTensor(dones)

        current_q = self.policy_net(states).gather(1, actions).squeeze(1)

        with torch.no_grad():
            next_q   = self.target_net(next_states).max(1)[0]
            target_q = rewards + GAMMA * next_q * (1 - dones)

        loss = nn.SmoothL1Loss()(current_q, target_q)

        self.optimizer.zero_grad()
        loss.backward()
        nn.utils.clip_grad_norm_(self.policy_net.parameters(), max_norm=10)
        self.optimizer.step()

        return loss.item()

    def update_target(self):
        self.target_net.load_state_dict(self.policy_net.state_dict())

    def decay_epsilon(self):
        self.epsilon = max(EPS_END, self.epsilon * EPS_DECAY)

# ====================== TRAINING ======================
env   = gym.make(ENV_NAME)
agent = DQNAgent(env.observation_space.shape[0], env.action_space.n)

rewards_history = []
avg_rewards     = []
episode_losses  = []
epsilons        = []

for episode in tqdm(range(EPISODES), desc="Training"):
    state, _ = env.reset(seed=SEED + episode)
    total_reward = 0
    done         = False
    step_losses  = []

    while not done:
        action                             = agent.select_action(state)
        next_state, reward, terminated, truncated, _ = env.step(action)
        done = terminated or truncated

        agent.memory.push(state, action, reward, next_state, done)
        state        = next_state
        total_reward += reward

        loss_val = agent.optimize_model()
        if loss_val is not None:
            step_losses.append(loss_val)

    agent.decay_epsilon()
    epsilons.append(agent.epsilon)
    rewards_history.append(total_reward)
    avg_rewards.append(np.mean(rewards_history[-100:]))
    episode_losses.append(np.mean(step_losses) if step_losses else 0.0)

    if episode % TARGET_UPDATE == 0:
        agent.update_target()

env.close()

# Save trained model
torch.save(agent.policy_net.state_dict(), "dqn_cartpole.pth")
print(f"\nTraining complete. Final 100-ep avg reward: {avg_rewards[-1]:.1f}")

# ====================== EVALUATION ======================
eval_env     = gym.make(ENV_NAME)
eval_rewards = []
agent.epsilon = 0.0  # greedy policy

for ep in range(20):
    state, _ = eval_env.reset(seed=1000 + ep)
    total    = 0
    done     = False
    while not done:
        action = agent.select_action(state)
        state, reward, terminated, truncated, _ = eval_env.step(action)
        done   = terminated or truncated
        total += reward
    eval_rewards.append(total)

eval_env.close()
print(f"Evaluation (20 episodes) — Mean: {np.mean(eval_rewards):.1f}, "
      f"Min: {np.min(eval_rewards):.0f}, Max: {np.max(eval_rewards):.0f}")

# ====================== PLOTS ======================
fig, axes = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle("Deep Q-Network (DQN) — CartPole-v1 Training Results",
             fontsize=16, fontweight="bold", y=1.01)

# --- Plot 1: Reward Curve ---
ax = axes[0, 0]
ax.plot(rewards_history, color="lightblue",  alpha=0.5, linewidth=0.8, label="Episode Reward")
ax.plot(avg_rewards,     color="navy",       linewidth=2.2,            label="100-Ep Moving Avg")
ax.axhline(y=475, color="red", linestyle="--", linewidth=1.8, label="Solved Threshold (475)")
ax.set_title("Training Reward Curve", fontweight="bold")
ax.set_xlabel("Episode")
ax.set_ylabel("Total Reward")
ax.legend()
ax.grid(True, alpha=0.3)

# --- Plot 2: Loss Curve ---
ax = axes[0, 1]
smoothed_loss = np.convolve(episode_losses, np.ones(20)/20, mode="valid")
ax.plot(episode_losses,  color="salmon",   alpha=0.4, linewidth=0.8, label="Episode Loss")
ax.plot(smoothed_loss,   color="darkred",  linewidth=2.2,            label="20-Ep Smoothed Loss")
ax.set_title("Training Loss Curve (Huber/SmoothL1)", fontweight="bold")
ax.set_xlabel("Episode")
ax.set_ylabel("Loss")
ax.legend()
ax.grid(True, alpha=0.3)

# --- Plot 3: Epsilon Decay ---
ax = axes[1, 0]
ax.plot(epsilons, color="forestgreen", linewidth=2)
ax.set_title("Epsilon (Exploration Rate) Decay", fontweight="bold")
ax.set_xlabel("Episode")
ax.set_ylabel("Epsilon")
ax.set_ylim(0, 1.05)
ax.grid(True, alpha=0.3)

# --- Plot 4: Evaluation Bar Chart ---
ax = axes[1, 1]
ax.bar(range(1, 21), eval_rewards, color="steelblue", edgecolor="navy", alpha=0.8)
ax.axhline(y=np.mean(eval_rewards), color="red",   linestyle="--",
           linewidth=2, label=f"Mean = {np.mean(eval_rewards):.1f}")
ax.axhline(y=475,                   color="orange", linestyle="--",
           linewidth=2, label="Solved Threshold (475)")
ax.set_title("Greedy Evaluation (20 Episodes)", fontweight="bold")
ax.set_xlabel("Evaluation Episode")
ax.set_ylabel("Total Reward")
ax.legend()
ax.grid(True, alpha=0.3, axis="y")

plt.tight_layout()
plt.savefig("dqn_cartpole_dashboard.png", dpi=300, bbox_inches="tight")
plt.show()

# Individual high-resolution saves for the report
# Reward curve
fig2, ax2 = plt.subplots(figsize=(12, 6))
ax2.plot(rewards_history, color="lightblue", alpha=0.5, linewidth=0.8, label="Episode Reward")
ax2.plot(avg_rewards,     color="navy",      linewidth=2.5,            label="100-Ep Moving Average")
ax2.axhline(y=475, color="red", linestyle="--", linewidth=2, label="Solved Threshold (475)")
ax2.set_title("DQN Training Reward Curve — CartPole-v1\n", fontsize=15, fontweight="bold")
ax2.set_xlabel("Episode", fontsize=12)
ax2.set_ylabel("Total Reward", fontsize=12)
ax2.legend(fontsize=11)
ax2.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("dqn_cartpole_rewards.png", dpi=300, bbox_inches="tight")
plt.close()

# Loss curve
fig3, ax3 = plt.subplots(figsize=(12, 6))
smoothed_loss = np.convolve(episode_losses, np.ones(20)/20, mode="valid")
ax3.plot(episode_losses, color="salmon",  alpha=0.4, linewidth=0.8, label="Episode Loss")
ax3.plot(smoothed_loss,  color="darkred", linewidth=2.5,            label="20-Ep Smoothed Loss")
ax3.set_title("DQN Training Loss Curve — CartPole-v1\n", fontsize=15, fontweight="bold")
ax3.set_xlabel("Episode", fontsize=12)
ax3.set_ylabel("Huber Loss", fontsize=12)
ax3.legend(fontsize=11)
ax3.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("dqn_cartpole_loss.png", dpi=300, bbox_inches="tight")
plt.close()

# Epsilon decay
fig4, ax4 = plt.subplots(figsize=(12, 6))
ax4.plot(epsilons, color="forestgreen", linewidth=2.5)
ax4.set_title("Epsilon Decay Schedule — Exploration vs Exploitation\n", fontsize=15, fontweight="bold")
ax4.set_xlabel("Episode", fontsize=12)
ax4.set_ylabel("Epsilon (Exploration Rate)", fontsize=12)
ax4.set_ylim(0, 1.05)
ax4.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("dqn_cartpole_epsilon.png", dpi=300, bbox_inches="tight")
plt.close()

# Evaluation bar chart
fig5, ax5 = plt.subplots(figsize=(12, 6))
ax5.bar(range(1, 21), eval_rewards, color="steelblue", edgecolor="navy", alpha=0.8, label="Episode Reward")
ax5.axhline(y=np.mean(eval_rewards), color="red",   linestyle="--",
            linewidth=2.5, label=f"Mean Reward = {np.mean(eval_rewards):.1f}")
ax5.axhline(y=475, color="orange", linestyle="--", linewidth=2.5, label="Solved Threshold (475)")
ax5.set_title("Greedy Evaluation Performance (20 Episodes)\n", fontsize=15, fontweight="bold")
ax5.set_xlabel("Evaluation Episode", fontsize=12)
ax5.set_ylabel("Total Reward", fontsize=12)
ax5.legend(fontsize=11)
ax5.grid(True, alpha=0.3, axis="y")
plt.tight_layout()
plt.savefig("dqn_cartpole_evaluation.png", dpi=300, bbox_inches="tight")
plt.close()

print("\nAll plots saved:")
print("  dqn_cartpole_dashboard.png  — 4-panel overview")
print("  dqn_cartpole_rewards.png    — reward curve")
print("  dqn_cartpole_loss.png       — loss curve")
print("  dqn_cartpole_epsilon.png    — epsilon decay")
print("  dqn_cartpole_evaluation.png — evaluation results")
