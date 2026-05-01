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
ENV_NAME = "CartPole-v1"
EPISODES = 800
BATCH_SIZE = 64
BUFFER_SIZE = 10000
GAMMA = 0.99
EPS_START = 1.0
EPS_END = 0.01
EPS_DECAY = 0.995
LR = 1e-3
TARGET_UPDATE = 10          # Update target network every N episodes
HIDDEN_SIZE = 128
SEED = 42

torch.manual_seed(SEED)
np.random.seed(SEED)
random.seed(SEED)

# ====================== REPLAY BUFFER ======================
class ReplayBuffer:
    def __init__(self, capacity):
        self.buffer = deque(maxlen=capacity)
    
    def push(self, state, action, reward, next_state, done):
        self.buffer.append((state, action, reward, next_state, done))
    
    def sample(self, batch_size):
        batch = random.sample(self.buffer, batch_size)
        state, action, reward, next_state, done = zip(*batch)
        return (np.array(state), np.array(action), np.array(reward),
                np.array(next_state), np.array(done))
    
    def __len__(self):
        return len(self.buffer)

# ====================== Q-NETWORK ======================
class DQN(nn.Module):
    def __init__(self, input_dim, output_dim, hidden_size=128):
        super(DQN, self).__init__()
        self.net = nn.Sequential(
            nn.Linear(input_dim, hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size, hidden_size),
            nn.ReLU(),
            nn.Linear(hidden_size, output_dim)
        )
    
    def forward(self, x):
        return self.net(x)

# ====================== DQN AGENT ======================
class DQNAgent:
    def __init__(self, state_dim, action_dim):
        self.policy_net = DQN(state_dim, action_dim, HIDDEN_SIZE)
        self.target_net = DQN(state_dim, action_dim, HIDDEN_SIZE)
        self.target_net.load_state_dict(self.policy_net.state_dict())
        self.optimizer = optim.Adam(self.policy_net.parameters(), lr=LR)
        self.memory = ReplayBuffer(BUFFER_SIZE)
        self.steps_done = 0
        self.epsilon = EPS_START
    
    def select_action(self, state):
        self.epsilon = max(EPS_END, self.epsilon * EPS_DECAY)
        if random.random() < self.epsilon:
            return random.randrange(2)  # CartPole has 2 actions
        else:
            with torch.no_grad():
                state_tensor = torch.FloatTensor(state).unsqueeze(0)
                q_values = self.policy_net(state_tensor)
                return q_values.max(1)[1].item()
    
    def optimize_model(self):
        if len(self.memory) < BATCH_SIZE:
            return
        
        states, actions, rewards, next_states, dones = self.memory.sample(BATCH_SIZE)
        
        states = torch.FloatTensor(states)
        actions = torch.LongTensor(actions).unsqueeze(1)
        rewards = torch.FloatTensor(rewards)
        next_states = torch.FloatTensor(next_states)
        dones = torch.FloatTensor(dones)
        
        # Current Q values
        current_q = self.policy_net(states).gather(1, actions).squeeze(1)
        
        # Target Q values
        with torch.no_grad():
            next_q = self.target_net(next_states).max(1)[0]
            target_q = rewards + (GAMMA * next_q * (1 - dones))
        
        # Loss
        loss = nn.MSELoss()(current_q, target_q)
        
        # Optimize
        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()
    
    def update_target(self):
        self.target_net.load_state_dict(self.policy_net.state_dict())

# ====================== TRAINING ======================
env = gym.make(ENV_NAME)
state_dim = env.observation_space.shape[0]   # 4
action_dim = env.action_space.n              # 2

agent = DQNAgent(state_dim, action_dim)
rewards_history = []
avg_rewards = []

print("Starting DQN training on CartPole...")

for episode in tqdm(range(EPISODES)):
    state, _ = env.reset(seed=SEED + episode)
    total_reward = 0
    done = False
    
    while not done:
        action = agent.select_action(state)
        next_state, reward, terminated, truncated, _ = env.step(action)
        done = terminated or truncated
        
        agent.memory.push(state, action, reward, next_state, done)
        state = next_state
        total_reward += reward
        
        agent.optimize_model()
    
    rewards_history.append(total_reward)
    avg_rewards.append(np.mean(rewards_history[-100:]))
    
    if episode % TARGET_UPDATE == 0:
        agent.update_target()
    
    if episode % 50 == 0:
        print(f"Episode {episode}, Reward: {total_reward:.0f}, Avg(100): {avg_rewards[-1]:.1f}, Epsilon: {agent.epsilon:.3f}")

# ====================== PLOTTING REWARD CURVES ======================
plt.figure(figsize=(10, 6))
plt.plot(rewards_history, label='Episode Reward', alpha=0.6)
plt.plot(avg_rewards, label='Moving Avg (100 eps)', linewidth=2)
plt.axhline(y=475, color='r', linestyle='--', label='Solved Threshold (475)')
plt.xlabel('Episode')
plt.ylabel('Total Reward')
plt.title('DQN Training on CartPole-v1')
plt.legend()
plt.grid(True)
plt.savefig('dqn_cartpole_rewards.png')
plt.show()


print("\nTraining completed!")
print(f"Final average reward (last 100 episodes): {avg_rewards[-1]:.1f}")

# ====================== EVALUATION ======================
def evaluate_agent(agent, n_episodes=10, render=False):
    env_eval = gym.make(ENV_NAME, render_mode="human" if render else None)
    rewards = []
    for _ in range(n_episodes):
        state, _ = env_eval.reset()
        total_r = 0
        done = False
        while not done:
            action = agent.select_action(state)
            state, r, terminated, truncated, _ = env_eval.step(action)
            done = terminated or truncated
            total_r += r
        rewards.append(total_r)
    print(f"Evaluation over {n_episodes} episodes - Average Reward: {np.mean(rewards):.1f}")
    env_eval.close()

evaluate_agent(agent, n_episodes=20)

# Optional: Save model
torch.save(agent.policy_net.state_dict(), 'dqn_cartpole.pth')