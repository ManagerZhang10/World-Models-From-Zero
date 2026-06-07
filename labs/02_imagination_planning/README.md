# Lab 02: Imagination Planning

This lab uses the learned transition model from a grid world to plan in imagination.

The agent does not search in the real environment. It searches over future action sequences inside the learned model and picks a path to the goal.

Run:

```bash
python3 run.py --quick
```

Interview takeaway:

> Once a world model predicts future states, it can be used as a cheap simulator. Planning means asking "what would happen if I did this action sequence?" before acting.

