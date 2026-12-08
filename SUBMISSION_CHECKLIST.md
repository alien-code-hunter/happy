# TAI911S Practical Assignment — Submission Checklist

**Due: 20 May 2026**

---

## Files to Submit

### 1. Written Report

- [ ] `report.docx` — Main report covering all four tasks with graphs and explanations

### 2. Source Code

- [ ] `import gymnasium as gym.py` — Full DQN implementation (rename to something cleaner before submitting, e.g. `dqn_cartpole.py`)

### 3. Trained Model

- [ ] `dqn_cartpole.pth` — Saved policy network weights after training

### 4. Training Graphs (should also be embedded in the report)

- [ ] `dqn_cartpole_rewards.png` — Episode reward curve with 100-episode moving average
- [ ] `dqn_cartpole_loss.png` — Training loss curve (Huber/SmoothL1)
- [ ] `dqn_cartpole_epsilon.png` — Epsilon decay schedule
- [ ] `dqn_cartpole_evaluation.png` — Greedy evaluation results (20 episodes)
- [ ] `dqn_cartpole_dashboard.png` — Four-panel combined training dashboard

---

## Before Submitting — Verify These

- [ ] Student number filled in on the cover page of `report.docx`
- [ ] Submission date filled in on the cover page of `report.docx`
- [ ] Source code file renamed from `import gymnasium as gym.py` to `dqn_cartpole.py`
- [ ] All five graphs are visible and correctly labelled inside the report
- [ ] Report covers all four tasks (25 marks each):
  - [ ] Task 1: Neural Q-Network
  - [ ] Task 2: Experience Replay Buffer
  - [ ] Task 3: Target Network
  - [ ] Task 4: Training tracking and reward curves
- [ ] Training was run to completion and graphs reflect the final model
- [ ] Model weights file (`dqn_cartpole.pth`) corresponds to the most recent training run

---

## Summary of File Count

| # | File                            | Purpose                  |
| - | ------------------------------- | ------------------------ |
| 1 | `report.docx`                 | Written report           |
| 2 | `dqn_cartpole.py`             | Source code              |
| 3 | `dqn_cartpole.pth`            | Trained model weights    |
| 4 | `dqn_cartpole_rewards.png`    | Reward curve graph       |
| 5 | `dqn_cartpole_loss.png`       | Loss curve graph         |
| 6 | `dqn_cartpole_epsilon.png`    | Epsilon decay graph      |
| 7 | `dqn_cartpole_evaluation.png` | Evaluation results graph |
| 8 | `dqn_cartpole_dashboard.png`  | Combined dashboard graph |

**Total: 8 files**
