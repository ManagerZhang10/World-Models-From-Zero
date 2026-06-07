#!/usr/bin/env python3
"""A tiny JEPA-style latent prediction demo.

The observation is a moving dot on a grid. We encode each frame as the dot
coordinate and predict the future coordinate. No pixel reconstruction is used.
"""

from __future__ import annotations

import argparse
import random
from collections import Counter, defaultdict


State = tuple[int, int]
Delta = tuple[int, int]


def move(state: State, delta: Delta, size: int) -> State:
    x, y = state
    dx, dy = delta
    return ((x + dx) % size, (y + dy) % size)


def sample_sequence(rng: random.Random, size: int, horizon: int) -> tuple[list[State], Delta]:
    state = (rng.randrange(size), rng.randrange(size))
    delta = rng.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])
    states = [state]
    for _ in range(horizon):
        state = move(state, delta, size)
        states.append(state)
    return states, delta


def infer_delta(previous: State, current: State, size: int) -> Delta:
    raw_dx = (current[0] - previous[0]) % size
    raw_dy = (current[1] - previous[1]) % size
    dx = -1 if raw_dx == size - 1 else raw_dx
    dy = -1 if raw_dy == size - 1 else raw_dy
    return (dx, dy)


class LatentPredictor:
    """Learns future motion in latent-delta space."""

    def __init__(self) -> None:
        self.delta_counts: dict[Delta, Counter[Delta]] = defaultdict(Counter)
        self.global_counts: Counter[Delta] = Counter()

    def observe(self, previous: State, current: State, future: State, size: int) -> None:
        context_delta = infer_delta(previous, current, size)
        future_delta = infer_delta(current, future, size)
        self.delta_counts[context_delta][future_delta] += 1
        self.global_counts[future_delta] += 1

    def predict(self, previous: State, current: State, size: int) -> State:
        context_delta = infer_delta(previous, current, size)
        counter = self.delta_counts.get(context_delta)
        if counter:
            delta = counter.most_common(1)[0][0]
        else:
            delta = self.global_counts.most_common(1)[0][0] if self.global_counts else (1, 0)
        return move(current, delta, size)


def train(seed: int, examples: int, size: int) -> LatentPredictor:
    rng = random.Random(seed)
    predictor = LatentPredictor()
    for _ in range(examples):
        states, _ = sample_sequence(rng, size=size, horizon=3)
        predictor.observe(states[0], states[1], states[2], size=size)
    return predictor


def evaluate(predictor: LatentPredictor, seed: int, examples: int, size: int) -> float:
    rng = random.Random(seed)
    correct = 0
    for _ in range(examples):
        states, _ = sample_sequence(rng, size=size, horizon=3)
        pred = predictor.predict(states[0], states[1], size=size)
        correct += pred == states[2]
    return correct / examples


def render_frame(state: State, size: int) -> str:
    rows = []
    for y in range(size):
        row = []
        for x in range(size):
            row.append("X" if (x, y) == state else ".")
        rows.append("".join(row))
    return "\n".join(rows)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--seed", type=int, default=23)
    args = parser.parse_args()

    size = 5
    predictor = train(seed=args.seed, examples=250 if args.quick else 2000, size=size)
    acc = evaluate(predictor, seed=args.seed + 1, examples=100, size=size)

    previous, current, true_future = [(0, 2), (1, 2), (2, 2)]
    pred_future = predictor.predict(previous, current, size=size)
    print(f"Latent future accuracy: {acc:.3f}")
    print(f"Context latent states: previous={previous}, current={current}")
    print(f"Predicted future latent: {pred_future}, true future: {true_future}")
    print("Predicted future frame:")
    print(render_frame(pred_future, size=size))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
