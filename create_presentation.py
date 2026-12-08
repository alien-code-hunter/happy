"""
Create an academic PowerPoint presentation for DQN CartPole project
Includes table of contents, sections, proper APA references, and detailed graph explanations
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
import os

# Create presentation
prs = Presentation()
prs.slide_width = Inches(10)
prs.slide_height = Inches(7.5)

# Define color scheme
DARK_BLUE = RGBColor(25, 55, 120)
LIGHT_BLUE = RGBColor(66, 139, 202)
WHITE = RGBColor(255, 255, 255)
GRAY = RGBColor(100, 100, 100)
BLACK = RGBColor(0, 0, 0)

def add_title_slide(title, subtitle=""):
    """Add a title slide"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = DARK_BLUE

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.0), Inches(9), Inches(2))
    title_frame = title_box.text_frame
    title_frame.word_wrap = True
    p = title_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    # Subtitle
    if subtitle:
        subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(9), Inches(2.5))
        subtitle_frame = subtitle_box.text_frame
        subtitle_frame.word_wrap = True
        p = subtitle_frame.paragraphs[0]
        p.text = subtitle
        p.font.size = Pt(24)
        p.font.color.rgb = LIGHT_BLUE
        p.alignment = PP_ALIGN.CENTER

    return slide

def add_section_slide(section_title):
    """Add a section divider slide"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = LIGHT_BLUE

    # Section title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(3), Inches(9), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.word_wrap = True
    p = title_frame.paragraphs[0]
    p.text = section_title
    p.font.size = Pt(48)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    return slide

def add_content_slide(title, content_items=None, image_path=None, image_width=4.5):
    """Add a content slide with optional image"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = WHITE

    # Add title bar
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.9))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE

    # Title text
    title_frame = title_shape.text_frame
    p = title_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.LEFT
    title_frame.margin_left = Inches(0.3)

    # Content
    if content_items:
        left = Inches(0.5) if image_path else Inches(0.5)
        width = 9 if not image_path else 5
        top = Inches(1.2)

        text_box = slide.shapes.add_textbox(left, top, Inches(width), Inches(5.8))
        text_frame = text_box.text_frame
        text_frame.word_wrap = True

        for i, item in enumerate(content_items):
            if i > 0:
                text_frame.add_paragraph()
            p = text_frame.paragraphs[i]
            p.text = item
            p.font.size = Pt(15)
            p.font.color.rgb = BLACK
            p.space_before = Pt(4)
            p.space_after = Pt(4)
            p.level = 0

    # Add image if provided
    if image_path and os.path.exists(image_path):
        img_left = Inches(5.8)
        img_top = Inches(1.2)
        slide.shapes.add_picture(image_path, img_left, img_top, width=Inches(image_width))

    return slide

def add_two_column_slide(title, left_items, right_items):
    """Add a two-column content slide"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = WHITE

    # Title bar
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.9))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = DARK_BLUE
    title_shape.line.color.rgb = DARK_BLUE
    title_frame = title_shape.text_frame
    p = title_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.LEFT
    title_frame.margin_left = Inches(0.3)

    # Left column
    left_box = slide.shapes.add_textbox(Inches(0.3), Inches(1.2), Inches(4.5), Inches(5.8))
    left_frame = left_box.text_frame
    left_frame.word_wrap = True
    for i, item in enumerate(left_items):
        if i > 0:
            left_frame.add_paragraph()
        p = left_frame.paragraphs[i]
        p.text = item
        p.font.size = Pt(13)
        p.font.color.rgb = BLACK
        p.space_before = Pt(3)
        p.space_after = Pt(3)

    # Right column
    right_box = slide.shapes.add_textbox(Inches(5.2), Inches(1.2), Inches(4.5), Inches(5.8))
    right_frame = right_box.text_frame
    right_frame.word_wrap = True
    for i, item in enumerate(right_items):
        if i > 0:
            right_frame.add_paragraph()
        p = right_frame.paragraphs[i]
        p.text = item
        p.font.size = Pt(13)
        p.font.color.rgb = BLACK
        p.space_before = Pt(3)
        p.space_after = Pt(3)

    return slide

# ========== SLIDE 1: TITLE ==========
add_title_slide(
    "Deep Q-Network for CartPole Control",
    "Implementation and Evaluation of Function Approximation in Reinforcement Learning"
)

# ========== SLIDE 2: TABLE OF CONTENTS ==========
slide = prs.slides.add_slide(prs.slide_layouts[6])
background = slide.background
fill = background.fill
fill.solid()
fill.fore_color.rgb = WHITE

title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.9))
title_shape.fill.solid()
title_shape.fill.fore_color.rgb = DARK_BLUE
title_shape.line.color.rgb = DARK_BLUE
title_frame = title_shape.text_frame
p = title_frame.paragraphs[0]
p.text = "Table of Contents"
p.font.size = Pt(40)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.LEFT
title_frame.margin_left = Inches(0.3)

toc_box = slide.shapes.add_textbox(Inches(1.5), Inches(1.5), Inches(7), Inches(5.5))
toc_frame = toc_box.text_frame
toc_frame.word_wrap = True

toc_items = [
    "1. Introduction",
    "   Problem statement and motivation",
    "",
    "2. Implementation",
    "   Architecture, experience replay, target network, training methodology",
    "",
    "3. Results and Analysis",
    "   Training metrics and performance evaluation",
    "",
    "4. Conclusion",
    "   Summary and future directions",
    "",
    "5. References",
]

for i, item in enumerate(toc_items):
    if i > 0:
        toc_frame.add_paragraph()
    p = toc_frame.paragraphs[i]
    p.text = item
    p.font.size = Pt(18)
    p.font.color.rgb = BLACK
    p.space_before = Pt(2)
    p.space_after = Pt(2)

# ========== SECTION: INTRODUCTION ==========
add_section_slide("1. Introduction")

# ========== SLIDE 4: PROBLEM STATEMENT ==========
add_content_slide(
    "The CartPole Problem",
    [
        "CartPole-v1 is a classic control benchmark from Gymnasium (Towers et al., 2024).",
        "",
        "Problem description:",
        "A pole is attached to a cart on a frictionless track. The agent must balance",
        "the pole by applying discrete left or right forces to the cart.",
        "",
        "Observation space: 4 continuous variables",
        "  (1) Cart position on track",
        "  (2) Cart velocity",
        "  (3) Pole angle from vertical",
        "  (4) Pole angular velocity",
        "",
        "Action space: 2 discrete actions (push left or push right)",
        "Reward: +1 for each timestep the pole remains upright",
        "Success: Mean reward of 475 or higher over 100 consecutive episodes",
    ]
)

# ========== SLIDE 5: MOTIVATION FOR DQN ==========
add_content_slide(
    "Motivation for Deep Q-Networks",
    [
        "Classical Q-learning limitation:",
        "Tabular Q-learning stores action values in a table Q(s, a), which requires",
        "discrete and low-dimensional state spaces.",
        "",
        "CartPole challenge:",
        "CartPole has a continuous state space (4 floating-point variables) that cannot",
        "be effectively discretized without losing information.",
        "",
        "Deep Q-Learning solution (Mnih et al., 2015):",
        "Approximate Q-function with a neural network: Q(s, a; theta)",
        "",
        "Advantages:",
        "  Function approximation handles continuous and high-dimensional states",
        "  Enables learning of complex state-action value mappings",
        "  Scales to more realistic control problems",
    ]
)

# ========== SECTION: IMPLEMENTATION ==========
add_section_slide("2. Implementation")

# ========== SLIDE 6: NEURAL NETWORK ARCHITECTURE ==========
add_content_slide(
    "Neural Q-Network Architecture",
    [
        "The Q-network is a feedforward neural network that maps states to action values.",
        "",
        "Network topology:",
        "  Input layer: 4 neurons (state vector)",
        "  Hidden layer 1: 128 neurons with ReLU activation",
        "  Hidden layer 2: 128 neurons with ReLU activation",
        "  Output layer: 2 neurons (Q-value for each action)",
        "",
        "Activation functions:",
        "  ReLU (Rectified Linear Unit) enables nonlinear function approximation",
        "  Output layer is linear (unbounded Q-values required for Bellman equation)",
        "",
        "Optimization:",
        "  Adam optimizer with learning rate = 5 times 10 to the power of negative 4",
        "  Huber (SmoothL1) loss function for robustness to outliers",
        "  Gradient clipping at norm 10 to prevent exploding gradients",
    ]
)

# ========== SLIDE 7: EXPERIENCE REPLAY BUFFER ==========
add_content_slide(
    "Experience Replay Buffer",
    [
        "Problem: Online learning from consecutive transitions",
        "Consecutive states are highly correlated because they come from the same",
        "episode trajectory. Neural networks assume i.i.d. training data, so this",
        "correlation destabilizes learning.",
        "",
        "Solution: Experience Replay (Lin, 1992)",
        "Store all transitions (s, a, r, s', done) in a circular buffer",
        "",
        "Implementation details:",
        "  Buffer capacity: 10,000 transitions",
        "  Mini-batch size: 64 transitions sampled uniformly at random",
        "  Sampling begins once 64 transitions have been collected",
        "",
        "Effect:",
        "  Breaks temporal correlation in training data",
        "  Improves sample efficiency by reusing transitions",
        "  Stabilizes neural network learning",
    ]
)

# ========== SLIDE 8: TARGET NETWORK ==========
add_content_slide(
    "Target Network Stabilization",
    [
        "Problem: Moving target during gradient updates",
        "In online Q-learning, the Bellman target y = r + gamma times max Q(s', a'; theta)",
        "uses the same network theta being updated. This creates a feedback loop.",
        "",
        "Consequence: Training becomes unstable and diverges.",
        "",
        "Solution: Maintain a frozen target network theta minus (Mnih et al., 2015)",
        "",
        "Implementation:",
        "  Two networks: policy_net (updated every step) and target_net (frozen)",
        "  Target network copied from policy network every 10 episodes",
        "  Bellman target uses frozen weights: y = r + gamma times max Q(s', a'; theta minus)",
        "",
        "Effect:",
        "  Provides stable target values during gradient descent",
        "  Reduces oscillation and divergence in training",
        "  Empirically improves convergence reliability",
    ]
)

# ========== SLIDE 9: TRAINING METHODOLOGY ==========
add_two_column_slide(
    "Training Procedure and Hyperparameters",
    [
        "TRAINING LOOP:",
        "1. Initialize replay buffer and networks",
        "2. For each episode:",
        "   a. Reset environment",
        "   b. With probability epsilon, take random action",
        "   c. Otherwise, take greedy action (max Q-value)",
        "   d. Store transition in replay buffer",
        "   e. Sample mini-batch and update policy network",
        "3. Periodically update target network",
        "4. Decay epsilon each episode",
        "",
        "EXPLORATION SCHEDULE:",
        "Epsilon starts at 1.0 (full exploration)",
        "Decays by factor 0.997 per episode",
        "Minimum value clamped at 0.01",
    ],
    [
        "HYPERPARAMETERS:",
        "Number of episodes: 800",
        "Discount factor (gamma): 0.99",
        "Learning rate: 5 times 10 to power negative 4",
        "Epsilon decay: 0.997 per episode",
        "Epsilon start: 1.0",
        "Epsilon end: 0.01",
        "Target update frequency: every 10 episodes",
        "Mini-batch size: 64",
        "Replay buffer capacity: 10,000",
        "Hidden layer size: 128 neurons",
        "",
        "LOSS FUNCTION:",
        "Huber (SmoothL1) loss for robustness",
        "Gradient clipping: maximum norm 10",
    ]
)

# ========== SECTION: RESULTS ==========
add_section_slide("3. Results and Analysis")

# ========== SLIDE 11: EPSILON DECAY ==========
slide = prs.slides.add_slide(prs.slide_layouts[6])
background = slide.background
fill = background.fill
fill.solid()
fill.fore_color.rgb = WHITE

title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.9))
title_shape.fill.solid()
title_shape.fill.fore_color.rgb = DARK_BLUE
title_shape.line.color.rgb = DARK_BLUE
title_frame = title_shape.text_frame
p = title_frame.paragraphs[0]
p.text = "Exploration Schedule: Epsilon Decay"
p.font.size = Pt(32)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.LEFT
title_frame.margin_left = Inches(0.3)

if os.path.exists("dqn_cartpole_epsilon.png"):
    slide.shapes.add_picture("dqn_cartpole_epsilon.png", Inches(0.7), Inches(1.1), width=Inches(4.2))

# Explanation
explain_box = slide.shapes.add_textbox(Inches(5.1), Inches(1.2), Inches(4.7), Inches(5.8))
explain_frame = explain_box.text_frame
explain_frame.word_wrap = True

explain_items = [
    "Interpretation:",
    "",
    "The green curve shows the exploration rate (epsilon) across 800 training episodes.",
    "",
    "Key observations:",
    "Epsilon starts at 1.0 (full random exploration)",
    "",
    "Decays exponentially with rate 0.997 per episode",
    "",
    "Asymptotically approaches minimum 0.01",
    "",
    "Transition:",
    "Early phase: agent explores broadly",
    "Later phase: agent exploits learned policy",
    "",
    "This schedule balances exploration of the state space with exploitation of good actions.",
]

for i, item in enumerate(explain_items):
    if i > 0:
        explain_frame.add_paragraph()
    p = explain_frame.paragraphs[i]
    p.text = item
    p.font.size = Pt(12)
    p.font.color.rgb = BLACK
    p.space_before = Pt(2)
    p.space_after = Pt(2)

# ========== SLIDE 12: REWARD CURVE ==========
slide = prs.slides.add_slide(prs.slide_layouts[6])
background = slide.background
fill = background.fill
fill.solid()
fill.fore_color.rgb = WHITE

title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.9))
title_shape.fill.solid()
title_shape.fill.fore_color.rgb = DARK_BLUE
title_shape.line.color.rgb = DARK_BLUE
title_frame = title_shape.text_frame
p = title_frame.paragraphs[0]
p.text = "Training Performance: Episode Rewards"
p.font.size = Pt(32)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.LEFT
title_frame.margin_left = Inches(0.3)

if os.path.exists("dqn_cartpole_rewards.png"):
    slide.shapes.add_picture("dqn_cartpole_rewards.png", Inches(0.7), Inches(1.1), width=Inches(4.2))

explain_box = slide.shapes.add_textbox(Inches(5.1), Inches(1.2), Inches(4.7), Inches(5.8))
explain_frame = explain_box.text_frame
explain_frame.word_wrap = True

explain_items = [
    "Graph components:",
    "",
    "Light blue: Per-episode rewards (noisy signal)",
    "",
    "Navy line: 100-episode moving average (smooth trend)",
    "",
    "Red dashed: CartPole-v1 solved threshold (475)",
    "",
    "Interpretation:",
    "Episodes 0-100: Low rewards due to random policy",
    "",
    "Episodes 100-300: Steady improvement in moving average",
    "",
    "Episodes 300-800: High variance around learned policy",
    "",
    "Meaning: Agent successfully learns to balance the pole for extended periods.",
]

for i, item in enumerate(explain_items):
    if i > 0:
        explain_frame.add_paragraph()
    p = explain_frame.paragraphs[i]
    p.text = item
    p.font.size = Pt(12)
    p.font.color.rgb = BLACK
    p.space_before = Pt(2)
    p.space_after = Pt(2)

# ========== SLIDE 13: LOSS CURVE ==========
slide = prs.slides.add_slide(prs.slide_layouts[6])
background = slide.background
fill = background.fill
fill.solid()
fill.fore_color.rgb = WHITE

title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.9))
title_shape.fill.solid()
title_shape.fill.fore_color.rgb = DARK_BLUE
title_shape.line.color.rgb = DARK_BLUE
title_frame = title_shape.text_frame
p = title_frame.paragraphs[0]
p.text = "Training Convergence: Huber Loss"
p.font.size = Pt(32)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.LEFT
title_frame.margin_left = Inches(0.3)

if os.path.exists("dqn_cartpole_loss.png"):
    slide.shapes.add_picture("dqn_cartpole_loss.png", Inches(0.7), Inches(1.1), width=Inches(4.2))

explain_box = slide.shapes.add_textbox(Inches(5.1), Inches(1.2), Inches(4.7), Inches(5.8))
explain_frame = explain_box.text_frame
explain_frame.word_wrap = True

explain_items = [
    "Graph components:",
    "",
    "Salmon: Per-episode Huber loss (raw signal)",
    "",
    "Dark red: 20-episode moving average (smooth trend)",
    "",
    "Interpretation:",
    "Episodes 0-100: High loss as buffer fills with diverse data",
    "",
    "Episodes 100-300: Loss gradually decreases as Q-values stabilize",
    "",
    "Episodes 300-800: Loss plateaus around convergence value",
    "",
    "Meaning:",
    "Decreasing loss indicates convergence of Q-function estimates",
    "",
    "Policy network predictions approach Bellman targets",
]

for i, item in enumerate(explain_items):
    if i > 0:
        explain_frame.add_paragraph()
    p = explain_frame.paragraphs[i]
    p.text = item
    p.font.size = Pt(12)
    p.font.color.rgb = BLACK
    p.space_before = Pt(2)
    p.space_after = Pt(2)

# ========== SLIDE 14: EVALUATION ==========
slide = prs.slides.add_slide(prs.slide_layouts[6])
background = slide.background
fill = background.fill
fill.solid()
fill.fore_color.rgb = WHITE

title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.9))
title_shape.fill.solid()
title_shape.fill.fore_color.rgb = DARK_BLUE
title_shape.line.color.rgb = DARK_BLUE
title_frame = title_shape.text_frame
p = title_frame.paragraphs[0]
p.text = "Policy Evaluation: Greedy Performance"
p.font.size = Pt(32)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.LEFT
title_frame.margin_left = Inches(0.3)

if os.path.exists("dqn_cartpole_evaluation.png"):
    slide.shapes.add_picture("dqn_cartpole_evaluation.png", Inches(0.7), Inches(1.1), width=Inches(4.2))

explain_box = slide.shapes.add_textbox(Inches(5.1), Inches(1.2), Inches(4.7), Inches(5.8))
explain_frame = explain_box.text_frame
explain_frame.word_wrap = True

explain_items = [
    "Evaluation protocol:",
    "After training completed, ran 20 episodes with epsilon fixed at 0.0",
    "(pure greedy policy with no exploration)",
    "",
    "Red dashed line: Mean evaluation reward across 20 episodes",
    "",
    "Orange dashed line: CartPole-v1 solved threshold (475)",
    "",
    "Interpretation:",
    "Evaluates generalization to unseen episode initializations",
    "",
    "Shows learned policy quality independent of training randomness",
    "",
    "Meaning:",
    "Agent successfully learns stable, generalizable policy",
    "",
    "Performs consistently across diverse situations",
]

for i, item in enumerate(explain_items):
    if i > 0:
        explain_frame.add_paragraph()
    p = explain_frame.paragraphs[i]
    p.text = item
    p.font.size = Pt(12)
    p.font.color.rgb = BLACK
    p.space_before = Pt(2)
    p.space_after = Pt(2)

# ========== SLIDE 15: DASHBOARD ==========
slide = prs.slides.add_slide(prs.slide_layouts[6])
background = slide.background
fill = background.fill
fill.solid()
fill.fore_color.rgb = WHITE

title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.9))
title_shape.fill.solid()
title_shape.fill.fore_color.rgb = DARK_BLUE
title_shape.line.color.rgb = DARK_BLUE
title_frame = title_shape.text_frame
p = title_frame.paragraphs[0]
p.text = "Combined Training Dashboard"
p.font.size = Pt(36)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.LEFT
title_frame.margin_left = Inches(0.3)

if os.path.exists("dqn_cartpole_dashboard.png"):
    slide.shapes.add_picture("dqn_cartpole_dashboard.png", Inches(0.5), Inches(1.1), width=Inches(9))

# Explanation at bottom
explain_box = slide.shapes.add_textbox(Inches(0.5), Inches(6.2), Inches(9), Inches(0.9))
explain_frame = explain_box.text_frame
explain_frame.word_wrap = True
p = explain_frame.paragraphs[0]
p.text = "Top-left: Reward curve. Top-right: Loss convergence. Bottom-left: Epsilon decay. Bottom-right: Greedy evaluation. The four-panel view demonstrates progressive learning, loss reduction, exploration decay, and stable policy performance."
p.font.size = Pt(12)
p.font.color.rgb = GRAY
p.alignment = PP_ALIGN.LEFT

# ========== SECTION: CONCLUSION ==========
add_section_slide("4. Conclusion")

# ========== SLIDE 16: SUMMARY ==========
add_content_slide(
    "Summary and Key Findings",
    [
        "Successfully implemented a complete Deep Q-Network agent that learns to balance CartPole.",
        "",
        "Key components implemented:",
        "  (1) Neural Q-network: 4-128-128-2 architecture with ReLU activations",
        "  (2) Experience replay buffer: 10,000 capacity, decorrelates training data",
        "  (3) Target network: 10-episode update frequency, stabilizes Bellman targets",
        "  (4) Training loop: 800 episodes with epsilon-greedy exploration and Huber loss",
        "",
        "Performance indicators:",
        "  Reward curve shows steady improvement in moving average",
        "  Loss curve demonstrates convergence of Q-value estimates",
        "  Epsilon decay successfully transitions from exploration to exploitation",
        "  Evaluation phase confirms learned policy generalizes to unseen episodes",
    ]
)

# ========== SLIDE 17: LIMITATIONS ==========
add_content_slide(
    "Limitations and Future Work",
    [
        "Limitations of current implementation:",
        "  Limited to discrete action spaces (e.g., cannot handle continuous control)",
        "  Performance depends heavily on hyperparameter selection",
        "  Sample efficiency could be improved with modern techniques",
        "",
        "Potential extensions:",
        "  Double DQN: reduces overestimation bias in Q-value updates",
        "  Dueling DQN: separates value and advantage function streams",
        "  Prioritized Experience Replay: samples important transitions more often",
        "  Distributional RL: learns distribution of returns, not just expected value",
        "  DDPG/TD3: extends to continuous action spaces",
        "",
        "Broader impact:",
        "DQN techniques enable deep reinforcement learning across robotics, game AI,",
        "autonomous systems, and resource allocation applications.",
    ]
)

# ========== SLIDE 18: REFERENCES ==========
slide = prs.slides.add_slide(prs.slide_layouts[6])
background = slide.background
fill = background.fill
fill.solid()
fill.fore_color.rgb = WHITE

title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.9))
title_shape.fill.solid()
title_shape.fill.fore_color.rgb = DARK_BLUE
title_shape.line.color.rgb = DARK_BLUE
title_frame = title_shape.text_frame
p = title_frame.paragraphs[0]
p.text = "5. References"
p.font.size = Pt(40)
p.font.bold = True
p.font.color.rgb = WHITE
p.alignment = PP_ALIGN.LEFT
title_frame.margin_left = Inches(0.3)

ref_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.8))
ref_frame = ref_box.text_frame
ref_frame.word_wrap = True

references = [
    "Lin, L.-J. (1992). Self-improving reactive agents based on reinforcement learning, planning and teaching. Machine Learning, 8(3-4), 293-321.",
    "",
    "Mnih, V., Kavukcuoglu, K., Silver, D., et al. (2015). Human-level control through deep reinforcement learning. Nature, 518(7540), 529-533.",
    "",
    "Paszke, A., Gross, S., Massa, F., et al. (2019). PyTorch: An imperative style, high-performance deep learning library. Advances in Neural Information Processing Systems, 32, 8026-8037.",
    "",
    "Sutton, R. S., & Barto, A. G. (2018). Reinforcement learning: An introduction (2nd ed.). MIT Press.",
    "",
    "Towers, M., Kwiatkowski, A., Terry, J., et al. (2024). Gymnasium: A standard interface for reinforcement learning environments. arXiv preprint arXiv:2407.17032.",
]

for i, ref in enumerate(references):
    if i > 0:
        ref_frame.add_paragraph()
    p = ref_frame.paragraphs[i]
    p.text = ref
    p.font.size = Pt(12)
    p.font.color.rgb = BLACK
    p.space_before = Pt(3)
    p.space_after = Pt(3)

# Save presentation
output_file = "DQN_CartPole_Presentation.pptx"
prs.save(output_file)
print(f"[OK] Academic PowerPoint presentation created: {output_file}")
print(f"\nPresentation structure:")
print("  Slide 1: Title slide")
print("  Slide 2: Table of contents")
print("  Slides 3-5: Introduction (problem statement and motivation)")
print("  Slides 6-10: Implementation (architecture, replay, target network, methodology)")
print("  Slides 11-15: Results (5 graphs with detailed explanations)")
print("  Slides 16-17: Conclusion (summary and future work)")
print("  Slide 18: APA-formatted references")
print(f"\nTotal slides: 18 (academic format with detailed graph explanations)")
