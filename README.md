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

## MVP Contents

| Module | Status | Value |
| --- | --- | --- |
| Roadmap | Started | Maps classic model-based RL to modern physical AI |
| Paper notes | Started | 12 key papers with Chinese deep-dive notes |
| Labs | Started | 3 CPU-friendly toy experiments |
| Interview pack | Started | Common questions and answer skeletons |
| Repo checks | Started | Schema and link checks for maintainability |

## Paper Tracks

- Classic model-based RL: World Models, PlaNet, Dreamer, DreamerV3, MuZero, Plan2Explore, TD-MPC2.
- Representation-first prediction: I-JEPA, V-JEPA 2.
- Generative world simulation: Genie, Sora, Cosmos, Cosmos 3.
- Embodied and driving applications: GAIA-1, robot-learning surveys, action-conditioned video world models.

## Run The Labs

No heavy dependencies are required for the first version.

```bash
cd MyProject/World-Models-From-Zero
python3 labs/01_latent_dynamics/run.py --quick
python3 labs/02_imagination_planning/run.py --quick
python3 labs/03_jepa_latent_prediction/run.py --quick
python3 scripts/check_repo.py
python3 -m unittest discover -s tests
```

## Project Philosophy

- Explain the route before listing papers.
- Prefer mechanisms over hype.
- Use tiny experiments to make interview answers concrete.
- Separate author claims from our interpretation.
- Keep resume claims evidence-backed: no fake star counts, no fake production use, no fake model training.

## Suggested Resume Wording

Use only after the repository is public and the artifacts exist:

> Founded and maintained `World-Models-From-Zero`, a job-oriented open-source roadmap for World Models and Embodied AI, covering key lines such as model-based RL, JEPA-style latent prediction, generative world simulation, and robot-learning world models. Built paper deep-dives, runnable minimal labs, and interview notes to help beginners build a practical technical map for embodied AI roles.

Update the wording with real star count, contributors, and traffic only after they are verified.

