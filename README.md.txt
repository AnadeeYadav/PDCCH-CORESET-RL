# Intelligent PDCCH/CORESET Configuration Optimization Using Deep Reinforcement Learning

## Overview

This project explores the use of Deep Reinforcement Learning (DRL) to optimize PDCCH (Physical Downlink Control Channel) and CORESET (Control Resource Set) configurations in 5G NR networks.

A Deep Q-Network (DQN) agent learns to select suitable CORESET configurations based on changing network conditions, including traffic load, active users, and Signal-to-Noise Ratio (SNR).

The proposed approach is evaluated against Random and Rule-Based baseline policies.

## Objectives

- Develop a simulated PDCCH/CORESET optimization environment.
- Implement a DQN-based reinforcement learning agent.
- Optimize configuration selection under varying network conditions.
- Compare DQN performance against Random and Rule-Based policies.
- Evaluate reward, reliability, resource utilization, and latency.

## Methodology

1. **Environment Development:** Simulate network conditions and available CORESET configurations.
2. **State Representation:** Represent network conditions using relevant traffic and channel information.
3. **Action Space:** Select from available CORESET configurations.
4. **Reward Function:** Evaluate configuration decisions using network performance metrics.
5. **DQN Training:** Train an agent to learn configuration-selection strategies.
6. **Evaluation:** Compare the trained agent against Random and Rule-Based policies.

## Experimental Results

The following are the current average results across 10 generated test datasets.

| Metric | DQN | Random | Rule-Based |
|---|---:|---:|---:|
| Reward | **0.702** | -2.255 | -0.006 |
| Reliability | 0.753 | 0.838 | **0.881** |
| Resource Usage | **0.661** | 0.917 | 0.791 |
| Latency (ms) | **1.187** | 4.853 | 1.951 |
| Scheduled Users | **9.943** | 3.513 | 6.868 |
| Unscheduled Users | **0.459** | 3.471 | 2.308 |

### Key Observations

- DQN achieves the highest average reward.
- DQN achieves the lowest resource usage and latency.
- DQN schedules the highest average number of users.
- Rule-Based achieves the highest reliability.
- Random policy demonstrates comparatively weaker overall performance.

## Performance Visualizations

The following graphs illustrate the comparative performance of DQN, Random, and Rule-Based policies across the evaluation metrics.

### 1. Reward Comparison

![Reward Comparison](results/graphs/reward_comparison.png)

### 2. Reliability Comparison

![Reliability Comparison](results/graphs/reliability_comparison.png)

### 3. Resource Usage Comparison

![Resource Usage Comparison](results/graphs/resource_usage_comparison.png)

### 4. Latency Comparison

![Latency Comparison](results/graphs/latency_ms_comparison.png)

### 5. User Scheduling Comparison

![User Scheduling Comparison](results/graphs/scheduled_users_comparison.png)

## Technologies Used

- Python
- PyTorch
- Stable-Baselines3
- Gymnasium
- NumPy
- Pandas
- Matplotlib
- Jupyter Notebook

## Project Structure

```text
PDCCH-CORESET-RL/
├── notebooks/
│   ├── 01_...
│   ├── 02_...
│   ├── 03_rl_environment.ipynb
│   ├── 04_dqn_training.ipynb
│   ├── 05_...
│   ├── 06_...
│   └── 07_final_evaluation.ipynb
│
├── src/
│   └── baselines.py
│
├── results/
│   ├── graphs/
│   │   ├── reward_comparison.png
│   │   ├── reliability_comparison.png
│   │   ├── resource_usage_comparison.png
│   │   ├── latency_ms_comparison.png
│   │   └── scheduled_users_comparison.png
│   │
│   └── tables/
│       └── final_results.csv
│
├── models/
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd PDCCH-CORESET-RL
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch Jupyter:

```bash
jupyter notebook
```

## Limitations

- Results are based on a simulated network environment.
- The experiments do not establish performance in a real 5G deployment.
- Further testing under unseen traffic and channel conditions would strengthen the evaluation.

## Future Scope

- Generalization testing under unseen network conditions.
- Multi-agent reinforcement learning.
- Integration with a more realistic 5G NR simulation environment.
- Evaluation using real network traces.

## Disclaimer

This is an academic simulation project and does not represent a production-ready 5G network implementation.