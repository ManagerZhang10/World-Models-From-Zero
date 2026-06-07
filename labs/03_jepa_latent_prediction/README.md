# Lab 03: JEPA-Style Latent Prediction

This lab demonstrates the JEPA intuition without neural-network dependencies.

Instead of reconstructing a full 2D frame, the model predicts a compact latent target: the future object position.

Run:

```bash
python3 run.py --quick
```

Interview takeaway:

> JEPA-style learning predicts in representation space. For world models, this means the model can focus on predictable semantic or physical structure instead of spending capacity on pixel-perfect reconstruction.

