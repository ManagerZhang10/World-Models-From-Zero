#!/usr/bin/env python3
"""Toy latent dynamics model for a deterministic grid world."""

from __future__ import annotations

import argparse
import random
from collections import Counter, defaultdict
from dataclasses import dataclass


Action = str
State = tuple[int, int]


ACTIONS: tuple[Action, ...] = ("up", "down", "left", "right")


@dataclass(frozen=True)
class GridWorld:
    width: int = 5
    height: int = 5
    walls: frozenset[State] = frozenset({(1, 1), (3, 2)})

    def step(self, state: State, action: Action) -> State:
        x, y = state
        if action == "up":
            y -= 1
        elif action == "down":
            y += 1
        elif action == "left":
            x -= 1
        elif action == "right":
            x += 1
        candidate = (x, y)
        if (
            x < 0
            or y < 0
            or x >= self.width
            or y >= self.height
            or candidate in self.walls
        ):
            return state
        return candidate


class TransitionModel:
    def __init__(self) -> None:
        self.counts: dict[tuple[State, Action], Counter[State]] = defaultdict(Counter)

    def observe(self, state: State, action: Action, next_state: State) -> None:
        self.counts[(state, action)][next_state] += 1

    def predict(self, state: State, action: Action) -> State:
        counter = self.counts.get((state, action))
        if not counter:
            return state
        return counter.most_common(1)[0][0]


def random_state(env: GridWorld, rng: random.Random) -> State:
    states = [
        (x, y)
        for x in range(env.width)
        for y in range(env.height)
        if (x, y) not in env.walls
    ]
    return rng.choice(states)


def collect_data(env: GridWorld, episodes: int, horizon: int, seed: int) -> list[tuple[State, Action, State]]:
    rng = random.Random(seed)
    data: list[tuple[State, Action, State]] = []
    for _ in range(episodes):
        state = random_state(env, rng)
        for _ in range(horizon):
            action = rng.choice(ACTIONS)
            next_state = env.step(state, action)
            data.append((state, action, next_state))
            state = next_state
    return data


def train(data: list[tuple[State, Action, State]]) -> TransitionModel:
    model = TransitionModel()
    for state, action, next_state in data:
        model.observe(state, action, next_state)
    return model


def accuracy(model: TransitionModel, data: list[tuple[State, Action, State]]) -> float:
    if not data:
        return 0.0
    correct = sum(1 for s, a, ns in data if model.predict(s, a) == ns)
    return correct / len(data)


def rollout(model: TransitionModel, start: State, actions: list[Action]) -> list[State]:
    states = [start]
    state = start
    for action in actions:
        state = model.predict(state, action)
        states.append(state)
    return states


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()

    env = GridWorld()
    episodes = 60 if args.quick else 300
    train_data = collect_data(env, episodes=episodes, horizon=12, seed=args.seed)
    test_data = collect_data(env, episodes=30, horizon=12, seed=args.seed + 1)
    model = train(train_data)

    print(f"Collected transitions: {len(train_data)}")
    print(f"Known state-action pairs: {len(model.counts)}")
    print(f"Test transition accuracy: {accuracy(model, test_data):.3f}")

    actions = ["right", "right", "down", "down", "left"]
    print(f"Example rollout from (0, 0) with {actions}:")
    print(" -> ".join(map(str, rollout(model, (0, 0), actions))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

