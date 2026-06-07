#!/usr/bin/env python3
"""Plan by rolling out action sequences inside a learned model."""

from __future__ import annotations

import argparse
import random
from collections import Counter, defaultdict, deque
from dataclasses import dataclass


Action = str
State = tuple[int, int]
ACTIONS: tuple[Action, ...] = ("up", "down", "left", "right")


@dataclass(frozen=True)
class GridWorld:
    width: int = 6
    height: int = 5
    walls: frozenset[State] = frozenset({(1, 1), (2, 1), (3, 1), (3, 2), (3, 3)})
    goal: State = (5, 4)

    def step(self, state: State, action: Action) -> tuple[State, int]:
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
            candidate = state
        reward = 10 if candidate == self.goal else -1
        return candidate, reward


class LearnedWorldModel:
    def __init__(self) -> None:
        self.transitions: dict[tuple[State, Action], Counter[State]] = defaultdict(Counter)
        self.rewards: dict[tuple[State, Action, State], Counter[int]] = defaultdict(Counter)

    def observe(self, state: State, action: Action, next_state: State, reward: int) -> None:
        self.transitions[(state, action)][next_state] += 1
        self.rewards[(state, action, next_state)][reward] += 1

    def predict(self, state: State, action: Action) -> tuple[State, int]:
        next_counter = self.transitions.get((state, action))
        if not next_counter:
            return state, -1
        next_state = next_counter.most_common(1)[0][0]
        reward_counter = self.rewards.get((state, action, next_state))
        reward = reward_counter.most_common(1)[0][0] if reward_counter else -1
        return next_state, reward


def collect_model(env: GridWorld, seed: int, steps: int) -> LearnedWorldModel:
    rng = random.Random(seed)
    states = [
        (x, y)
        for x in range(env.width)
        for y in range(env.height)
        if (x, y) not in env.walls
    ]
    model = LearnedWorldModel()
    state = rng.choice(states)
    for _ in range(steps):
        action = rng.choice(ACTIONS)
        next_state, reward = env.step(state, action)
        model.observe(state, action, next_state, reward)
        state = next_state if rng.random() > 0.05 else rng.choice(states)
    return model


def plan(model: LearnedWorldModel, start: State, goal: State, max_depth: int) -> list[Action]:
    queue: deque[tuple[State, list[Action]]] = deque([(start, [])])
    visited = {start}
    while queue:
        state, path = queue.popleft()
        if state == goal:
            return path
        if len(path) >= max_depth:
            continue
        for action in ACTIONS:
            next_state, _ = model.predict(state, action)
            key = (next_state, len(path) + 1)
            if key in visited:
                continue
            visited.add(key)
            queue.append((next_state, path + [action]))
    return []


def execute(env: GridWorld, start: State, actions: list[Action]) -> tuple[State, int, list[State]]:
    state = start
    total_reward = 0
    states = [state]
    for action in actions:
        state, reward = env.step(state, action)
        total_reward += reward
        states.append(state)
    return state, total_reward, states


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--seed", type=int, default=11)
    args = parser.parse_args()

    env = GridWorld()
    model = collect_model(env, seed=args.seed, steps=600 if args.quick else 2500)
    start = (0, 0)
    actions = plan(model, start=start, goal=env.goal, max_depth=14)
    final_state, total_reward, states = execute(env, start, actions)

    print(f"Known transitions: {len(model.transitions)}")
    print(f"Planned actions: {actions}")
    print(f"Executed states: {' -> '.join(map(str, states))}")
    print(f"Final state: {final_state}, goal: {env.goal}, total_reward: {total_reward}")
    print(f"Success: {final_state == env.goal}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

