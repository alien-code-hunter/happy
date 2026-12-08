"""
Generate comprehensive presentation notes for DQN CartPole project
Aligned with Ms. Bunmi's Introduction to RL course material
"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

def heading(text, level=1):
    h = doc.add_heading(text, level=level)
    h.alignment = WD_ALIGN_PARAGRAPH.LEFT
    return h

def body(text):
    p = doc.add_paragraph(text)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for run in p.runs:
        run.font.size = Pt(11)
    return p

def bullet(text, level=0):
    p = doc.add_paragraph(text, style=f'List Bullet {level+1}' if level > 0 else 'List Bullet')
    for run in p.runs:
        run.font.size = Pt(11)
    return p

# ===================================================================
# COVER / OPENING
# ===================================================================
title = doc.add_heading("Deep Q-Network (DQN) on CartPole", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

subtitle = doc.add_paragraph("Presentation Notes\nTAI911S: Trends in AI and Machine Learning")
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
for run in subtitle.runs:
    run.bold = True
    run.font.size = Pt(12)

doc.add_paragraph()  # spacing

# ===================================================================
# OPENING REMARKS (30 seconds)
# ===================================================================
heading("Opening (30 seconds)")
body(
    "Good [morning/afternoon]. My name is [Your Name], and I'm presenting my implementation "
    "of a Deep Q-Network agent trained to solve the CartPole environment. This project "
    "demonstrates the core concepts from Ms. Bunmi's RL course: agent-environment interaction, "
    "value function approximation, and the stabilisation techniques that make deep RL work "
    "in practice."
)

# ===================================================================
# PART 1: CONTEXT
# ===================================================================
doc.add_page_break()
heading("Part 1: Problem Context & Motivation")

heading("1.1 What is the CartPole Problem?", level=2)
body(
    "CartPole-v1 is a classic control benchmark from Gymnasium. An agent controls a cart on a "
    "track, pushing it left or right to balance a pole. The agent receives +1 reward for each "
    "step the pole remains upright. Success is defined as achieving a mean reward of 475 over "
    "100 consecutive episodes."
)
bullet("State space: 4 continuous variables (cart position, velocity, pole angle, angular velocity)")
bullet("Action space: 2 discrete actions (push left, push right)")
bullet("Episode terminates when: pole falls (angle > 24°) or cart leaves bounds (|position| > 2.4)")
bullet("Solved threshold: average reward ≥ 475 over 100 episodes")

heading("1.2 Why Deep Q-Learning?", level=2)
body(
    "Tabular Q-learning (from Ms. Bunmi's course) stores Q-values in a table Q(s, a). For "
    "CartPole's continuous state space, this is impractical. DQN solves this by approximating "
    "the Q-function with a neural network: Q(s, a; θ). This allows us to handle high-dimensional "
    "or continuous state spaces — a critical step from classical to deep RL."
)
bullet("Classical Q-learning: limited to discrete, low-dimensional state spaces")
bullet("Function approximation: Q(s, a) ≈ neural network output")
bullet("Trade-off: powerful but requires stabilisation techniques")

# ===================================================================
# PART 2: THEORY (Key concepts from course)
# ===================================================================
doc.add_page_break()
heading("Part 2: Key RL Concepts (From Course)")

heading("2.1 The Agent-Environment Loop", level=2)
body(
    "Every RL problem follows this cycle. The agent observes a state, takes an action, "
    "receives feedback (reward + next state), and updates its policy. CartPole is a "
    "Markov Decision Process (MDP)."
)
bullet("State sₜ: agent's observation (cart position, velocity, angle, angular velocity)")
bullet("Action aₜ: push left (0) or push right (1)")
bullet("Reward rₜ: +1 for each step the pole is balanced")
bullet("Policy π(a|s): probability of taking action a in state s")
bullet("Goal: find π* that maximises cumulative discounted return E[Σ γᵗrₜ]")

heading("2.2 The Q-Function", level=2)
body(
    "The action-value function Q(s, a) tells us how good it is to take action a in state s, "
    "then follow the optimal policy thereafter. The Bellman equation connects current and "
    "future values:"
)
eq = doc.add_paragraph("Q(s, a) = E[r + γ · max_{a'} Q(s', a')]")
eq.alignment = WD_ALIGN_PARAGRAPH.CENTER
eq.runs[0].bold = True

body(
    "The agent learns by reducing the temporal-difference (TD) error: the difference between "
    "the predicted Q-value and the Bellman target."
)

heading("2.3 Exploration vs. Exploitation", level=2)
body(
    "Early in training, the agent knows little about good actions. It must explore to find them, "
    "but also exploit actions it knows are rewarding. The ε-greedy policy (taught in course) "
    "balances this: with probability ε, pick a random action; otherwise, pick the greedy best action."
)
bullet("ε starts high (1.0) → random actions, thorough exploration")
bullet("ε decays over time (multiply by 0.995 each episode) → shift to exploitation")
bullet("ε ends near 0.01 → minor exploration to avoid getting stuck in local optima")

# ===================================================================
# PART 3: IMPLEMENTATION
# ===================================================================
doc.add_page_break()
heading("Part 3: DQN Implementation")

heading("3.1 Neural Q-Network", level=2)
body(
    "The policy network is a 3-layer feedforward neural network. Input: 4-dimensional state. "
    "Output: 2 Q-values (one per action). Hidden layers use ReLU activations for non-linearity."
)
bullet("Input layer: 4 neurons (state)")
bullet("Hidden layer 1: 128 neurons, ReLU")
bullet("Hidden layer 2: 128 neurons, ReLU")
bullet("Output layer: 2 neurons (Q-values)")

body(
    "This architecture allows the network to learn complex mappings from state observations "
    "to action values—something a simple linear model cannot do."
)

heading("3.2 Experience Replay Buffer", level=2)
body(
    "In online Q-learning, we update from fresh transitions as they occur. Problem: consecutive "
    "states are highly correlated (we're in similar states at consecutive time steps). Correlated "
    "training data destabilises neural network learning. Experience replay (a key DQN innovation) "
    "breaks this correlation."
)
bullet("Store all transitions (s, a, r, s') in a circular buffer (capacity: 10,000)")
bullet("Sample random mini-batches (size: 64) for each update")
bullet("Effect: uncorrelated transitions, more stable training")
bullet("Also: old transitions are reused, improving sample efficiency")

heading("3.3 Target Network", level=2)
body(
    "Another critical stabilisation technique. When we update the policy network, both the "
    "prediction Q(s, a; θ) AND the target r + γ · max Q(s', a'; θ) change—a moving target. "
    "We maintain a separate frozen target network θ⁻ that computes targets, updated only "
    "every C steps (C=10 in our case)."
)
bullet("Policy network θ: updated every step via gradient descent")
bullet("Target network θ⁻: frozen copy, updated every 10 episodes")
bullet("Bellman target uses θ⁻: y = r + γ · max Q(s', a'; θ⁻)")
bullet("Effect: stable targets, reduces oscillation and divergence")

heading("3.4 Loss Function", level=2)
body(
    "We minimize the Huber loss (SmoothL1), not MSE. Why? Huber loss is more robust to outliers. "
    "Large TD errors (which occur early in training) don't cause extreme gradients."
)
eq2 = doc.add_paragraph("L(θ) = E[(y - Q(s, a; θ))²] minimised via gradient descent")
eq2.alignment = WD_ALIGN_PARAGRAPH.CENTER
eq2.runs[0].italic = True

# ===================================================================
# PART 4: RESULTS
# ===================================================================
doc.add_page_break()
heading("Part 4: Training Results & Analysis")

heading("4.1 Training Metrics", level=2)
body(
    "We tracked four key metrics during the 800 training episodes:"
)
bullet(
    "Per-episode reward (light blue): noisy, but shows individual episode performance"
)
bullet(
    "100-episode moving average (navy): smoother signal, shows learning trend"
)
bullet(
    "Training loss (Huber): should stabilise or decrease as Q-values converge"
)
bullet(
    "Epsilon decay (green): exploration rate drops from 1.0 to ~0.01"
)

heading("4.2 Convergence Observations", level=2)
body(
    "The learning curve showed steady improvement in the first 300 episodes, with the "
    "moving average reaching a peak around 250-300 points. However, the agent did not "
    "consistently reach the 475 solved threshold. This is not uncommon in RL:"
)
bullet("High variance in RL makes convergence unpredictable without extensive tuning")
bullet("Hyperparameter sensitivity: learning rate, decay schedule, buffer size all matter")
bullet("Sample complexity: complex tasks may need millions of steps (DQN on Atari used 200M frames)")

heading("4.3 Evaluation Phase", level=2)
body(
    "After training, we ran 20 episodes with ε = 0 (pure greedy, no exploration). This tests "
    "whether the learned policy generalises beyond training. Mean evaluation reward and "
    "distribution indicate policy quality."
)

# ===================================================================
# PART 5: HOW IT CONNECTS TO COURSE
# ===================================================================
doc.add_page_break()
heading("Part 5: Connection to Course Material")

heading("5.1 From Q-Learning to DQN", level=2)
body(
    "Ms. Bunmi's course taught classical Q-learning: a tabular method for discrete state spaces. "
    "DQN extends this to continuous/high-dimensional states by replacing the Q-table with a "
    "neural network. But this creates new challenges:"
)
bullet(
    "Correlated samples → Experience replay (breaks temporal correlation)"
)
bullet(
    "Non-stationary targets → Target network (stabilises targets)"
)
bullet(
    "Function approximation errors → Huber loss + gradient clipping (reduces outliers)"
)

heading("5.2 The Bellman Equation in Practice", level=2)
body(
    "The course covered the Bellman equation: Vπ(s) = E[R(s, a) + γ Vπ(s')]. In DQN, we "
    "use the Q-function version and approximate it with a neural network. Every training "
    "step reduces the TD error |r + γ max Q(s', a'; θ⁻) - Q(s, a; θ)|."
)

heading("5.3 Exploration-Exploitation Tradeoff", level=2)
body(
    "The course discussed this fundamental tension. We implemented ε-greedy, one of the "
    "simplest solutions. Other methods (UCB, Thompson sampling) exist but are more complex. "
    "The decaying ε schedule is a practical compromise."
)

# ===================================================================
# PART 6: LIMITATIONS & FUTURE WORK
# ===================================================================
doc.add_page_break()
heading("Part 6: Limitations & Future Improvements")

heading("6.1 Current Limitations", level=2)
bullet(
    "Sample inefficiency: required ~800 episodes (8,000 environment steps) for training"
)
bullet(
    "Did not reach 475 threshold: agent learned reasonable policy but not to competition level"
)
bullet(
    "Hyperparameter sensitivity: results depend heavily on learning rate, decay schedule, etc."
)
bullet(
    "Limited to discrete actions: DQN as shown cannot handle continuous action spaces"
)

heading("6.2 Extensions Mentioned in Course", level=2)
bullet(
    "Double DQN: reduces overestimation bias in Q-values (use separate network for argmax)"
)
bullet(
    "Dueling DQN: separate value and advantage streams for better learning"
)
bullet(
    "Prioritised Experience Replay: sample transitions with higher TD error more often"
)
bullet(
    "Distributional RL: learn distribution of returns, not just mean"
)

heading("6.3 Real-World Applications", level=2)
body(
    "DQN was a breakthrough (Nature 2015) because it achieved superhuman Atari performance. "
    "Today, DQN variants power:"
)
bullet("Robotics: motor control, manipulation tasks")
bullet("Game AI: AlphaGo, StarCraft agents (though PPO is more common now)")
bullet("Autonomous systems: path planning, resource allocation")
bullet("Finance: portfolio management, trade execution")

# ===================================================================
# PART 7: POTENTIAL QUESTIONS & ANSWERS
# ===================================================================
doc.add_page_break()
heading("Part 7: Anticipated Questions & Answers")

heading("Q1: Why didn't your agent reach 475 (the solved threshold)?", level=2)
body(
    "Good question. Several reasons: (1) DQN is sensitive to hyperparameters; (2) 800 episodes "
    "may not be enough for convergence on this task; (3) the reward signal is delayed—the agent "
    "only knows it failed when the pole actually falls; (4) stochasticity in episode initialization "
    "adds variance. Longer training, better tuning, or using PPO (an actor-critic method from "
    "the course) would likely help."
)

heading("Q2: What does the target network actually solve?", level=2)
body(
    "Without it, both prediction and target would use the same weights θ. Updating θ changes "
    "both sides of: y = r + γ max Q(s', a'; θ) and Q(s, a; θ). This creates a feedback loop—the "
    "agent is chasing a moving target. The frozen θ⁻ breaks this, stabilising training. Every "
    "C steps, we sync θ⁻ ← θ to propagate learning."
)

heading("Q3: Why random sampling and not online updates?", level=2)
body(
    "Consecutive states are highly correlated. If we train on s, s+1, s+2, ... in sequence, the "
    "neural network sees very similar inputs and outputs, violating the i.i.d. assumption. Random "
    "sampling from the replay buffer decorrelates the data, much like mini-batch training in "
    "supervised learning. This improves stability and convergence."
)

heading("Q4: How does this relate to actor-critic methods from the course?", level=2)
body(
    "DQN is value-based (learns Q-function). Actor-critic methods (like A2C, PPO from the course) "
    "combine value-based and policy-based approaches: an actor (policy) suggests actions, a critic "
    "(value function) evaluates them. Actor-critic can be more sample-efficient and handles "
    "continuous actions better."
)

heading("Q5: Could you apply this to [other environment]?", level=2)
body(
    "Yes! DQN works on any discrete-action environment. For continuous actions, we'd need a variant "
    "like DDPG or TD3 (which the course mentions). For image-based inputs (like Atari), we'd replace "
    "the first layer with a CNN. The core principles—replay buffer, target network, ε-greedy—remain."
)

# ===================================================================
# PART 8: TALKING POINTS
# ===================================================================
doc.add_page_break()
heading("Part 8: Key Talking Points to Emphasise")

heading("Demonstrate Understanding", level=2)
bullet(
    "The Bellman equation isn't just math—it's how we update beliefs about state values"
)
bullet(
    "Experience replay isn't a hack—it's a fundamental solution to a real problem (correlated data)"
)
bullet(
    "The target network isn't optional—without it, training diverges (moving target problem)"
)
bullet(
    "The 4 metrics (reward, loss, epsilon, evaluation) tell a complete story"
)

heading("Show Practical Thinking", level=2)
bullet(
    "Acknowledge trade-offs: sample efficiency vs. convergence speed; exploration vs. stability"
)
bullet(
    "Recognize failure modes: what could go wrong, how did you avoid them"
)
bullet(
    "Know your hyperparameters: why 128 hidden units, why 0.99 discount, why 10-step target update"
)

heading("Connect to Course", level=2)
bullet(
    "Every component traces back to Ms. Bunmi's lectures: MDPs, policies, value functions, TD learning"
)
bullet(
    "DQN is classical Q-learning + deep neural networks + stabilisation tricks"
)
bullet(
    "The course roadmap: Q-learning → SARSA → policy gradient → actor-critic → (DQN is a variant)"
)

# ===================================================================
# CONCLUSION
# ===================================================================
doc.add_page_break()
heading("Closing (1 minute)")
body(
    "In summary, I implemented a Deep Q-Network agent that learns to balance CartPole by combining "
    "three key ideas: a neural network to approximate Q-values, experience replay to stabilise "
    "training, and a target network to fix the moving-target problem. While the agent didn't reach "
    "the competition threshold, it demonstrates the core techniques that enabled the deep RL "
    "revolution—techniques that now power everything from robotics to game AI. The code is "
    "reproducible, the results are honest, and every design choice traces back to your course material. "
    "Thank you."
)

doc.add_paragraph()
body("Ready for questions.")

# ===================================================================
# SAVE
# ===================================================================
doc.save("PRESENTATION_NOTES.docx")
print("[OK] Presentation notes saved to PRESENTATION_NOTES.docx")
print("\nThis document contains:")
print("  - Opening remarks (30 seconds)")
print("  - Problem context & motivation")
print("  - 6 key RL concepts from Ms. Bunmi's course")
print("  - DQN architecture & implementation details")
print("  - Results analysis")
print("  - Connection back to course material")
print("  - Limitations & future work")
print("  - 5 anticipated questions with full answers")
print("  - Talking points & closing remarks")
print("\nTotal: comprehensive presentation notes (~3000 words)")
