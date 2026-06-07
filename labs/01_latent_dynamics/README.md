# Lab 01: Latent Dynamics

This lab teaches the smallest world-model loop:

```text
experience: (state, action, next_state)
        -> learn transition model
        -> predict next latent state
        -> evaluate prediction accuracy
```

The environment is a tiny grid world. The "latent state" is the coordinate `(x, y)`, not pixels. This keeps the experiment focused on the world-model idea rather than neural network tooling.

Run:

```bash
python3 run.py --quick
```

Expected output:

- number of transitions collected,
- transition prediction accuracy,
- a few predicted rollouts.

Interview takeaway:

> A world model can be learned from interaction data. Even a table-based model already shows the core loop: compress state, learn action-conditioned dynamics, and predict future latent states.

