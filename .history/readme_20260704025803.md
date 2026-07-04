# Multi-Agent Reinforcement Learning (MARL) Environment Smoke Test

## Project Overview

This project was completed as the first milestone of a Multi-Agent Reinforcement Learning (MARL) research project.

The objective of this task was to successfully install, configure, and verify a working multi-agent environment before developing more advanced simulations such as cooperative games and social behavior models.

The environment selected for this smoke test is **Simple Spread** from **MPE2 (Multi-Agent Particle Environments)**, which is compatible with the current PettingZoo ecosystem.

---

## Objectives

* Install the MARL software stack.
* Configure a Python virtual environment.
* Install PettingZoo and MPE2.
* Verify that multiple agents can interact successfully.
* Execute a working MARL environment without runtime errors.

---

## Technologies

* Python 3.11
* PettingZoo 1.26.1
* MPE2
* Gymnasium
* Ray RLlib
* SuperSuit
* Shimmy
* NumPy
* Pygame

---

## Project Structure

```text
MARL_Environment/
│
├── scripts/
│   ├── mpe_smoke_test.py
│   └── render_demo.py
│
├── screenshots/
│   └── terminal_output.png
│
├── requirements.txt
├── README.md
├── report.pdf
└── .gitignore
```

---

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it (Windows):

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Smoke Test

```bash
python scripts/mpe_smoke_test.py
```

---

## Smoke Test Description

The selected environment (**Simple Spread**) contains three cooperative agents.

Each agent:

* observes the environment,
* receives a reward,
* selects an action,
* interacts with the environment.

Random actions are used only to verify that the environment functions correctly.

---

## Results

The smoke test completed successfully.

* Environment initialized correctly.
* Three agents were detected.
* Random actions were executed.
* Rewards were returned correctly.
* No runtime errors occurred.

---

## Future Work

The next phase of the project includes:

* RLlib integration
* PPO training
* TensorBoard visualization
* Performance evaluation
* Chimpanzee vs. Bonobo behavior simulation
