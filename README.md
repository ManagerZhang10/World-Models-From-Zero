# World Models From Zero

A job-oriented learning roadmap for World Models and Embodied AI.

This repository is for learners who ask:

- How do I get into world models if I only know basic ML or LLMs?
- Which papers should I read for embodied AI, robotics, autonomous driving, and interactive simulation roles?
- How do I explain Dreamer, MuZero, JEPA, Genie, Cosmos, and V-JEPA in interviews?
- What tiny experiments can I run to understand latent dynamics, imagination, and planning?

Most world-model repositories are excellent paper lists. This project is different: it is a learning path with paper deep-dives, minimal runnable labs, interview notes, and role-oriented reading maps.

[中文入口](./README.zh-CN.md)

## Who This Helps

| Reader goal | What to read first |
| --- | --- |
| I want a world-model / embodied AI job | [Job-oriented roadmap](./docs/roadmap/job_oriented_roadmap.md) |
| I want the core papers, not a giant list | [Paper index](./data/papers.yaml) |
| I want to explain world models in interviews | [Interview Q&A](./docs/interview/world_model_interview_qa.md) |
| I want runnable intuition | [Labs](./labs) |

## Core Idea

A world model is a predictive internal model of how an environment evolves. Depending on the research line, it may predict:

- latent states rather than pixels,
- rewards and values for planning,
- future video frames or 3D worlds,
- action-conditioned robot futures,
- object-centric or physically grounded state transitions.

For job preparation, the practical question is not just "what is a world model?" It is:

> What is the state, what is the action, what future is predicted, and how does the prediction help planning, control, data generation, or evaluation?

## What You Can Learn

| Module | What it gives you |
| --- | --- |
| Roadmap | A structured path from classic model-based RL to modern physical AI |
| Paper notes | Key papers explained by mechanism, not just abstract summaries |
| Labs | CPU-friendly toy experiments for latent dynamics, planning, and JEPA-style prediction |
| Interview pack | Answer skeletons for common world-model and embodied-AI questions |
| Paper index | A compact map for choosing what to read for a target role |

## Paper Tracks

- Classic model-based RL: World Models, PlaNet, Dreamer, DreamerV3, MuZero, Plan2Explore, TD-MPC2.
- Representation-first prediction: I-JEPA, V-JEPA 2, and the four-part Chinese series [JEPA: from collapse to SADL](./docs/jepa_series/README.md) (JEPA & collapse → LeWorldModel → INTACT → SADL).
- Generative world simulation: Genie, Sora, Cosmos, Cosmos 3.
- Embodied and driving applications: GAIA-1, robot-learning surveys, action-conditioned video world models.

## Run The Labs

No heavy dependencies are required for the first version.

```bash
cd World-Models-From-Zero
python3 labs/01_latent_dynamics/run.py --quick
python3 labs/02_imagination_planning/run.py --quick
python3 labs/03_jepa_latent_prediction/run.py --quick
python3 scripts/check_repo.py
python3 -m unittest discover -s tests
```

## How To Use This For Job Preparation

1. Start with the [job-oriented roadmap](./docs/roadmap/job_oriented_roadmap.md) to understand the main technical branches.
2. Pick 6-8 papers from `data/papers.yaml` that match your target role: robotics, autonomous driving, video world models, or model-based RL.
3. Read the notes before reading full papers so you know what mechanism to look for.
4. Run the three labs and rewrite the results in your own words: state, action, prediction target, and how prediction supports planning or control.
5. Use the [interview Q&A](./docs/interview/world_model_interview_qa.md) to turn paper knowledge into answers.
6. Build your own short write-up or portfolio demo from what you learned.

## Learning Principles

- Understand the route before collecting more papers.
- Prefer mechanisms over hype.
- Always ask: what is the state, what is the action, what future is predicted, and how is the prediction used?
- Use tiny experiments to make interview answers concrete.
- Separate what the paper proves from what the field still needs to solve.
