[![PyPI](https://img.shields.io/pypi/v/behavior-tree-py.svg)](https://pypi.org/project/behavior-tree-py/)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

# behavior-tree-py

Lightweight behavior tree library with primate-inspired node types. Composable, async-ready, minimal deps.

```python
from behavior_tree import Sequence, Selector, Action, Condition, BehaviorTree, Status

# Define actions
def forage():
    print("Foraging for food")
    return Status.SUCCESS

def is_hungry():
    return True

# Build tree
tree = BehaviorTree(
    Sequence([
        Condition(is_hungry, name="Check hunger"),
        Action(forage, name="Forage"),
    ])
)

# Tick
tree.tick()  # → SUCCESS
```

## Why

Behavior trees model decision-making as composable nodes. Common in game AI, robotics, and agent systems. This library keeps it simple: pure Python, no heavyweight dependencies, easy to test.

## Install

```bash
pip install behavior-tree-py
```

Python 3.10+ required.

## Usage

### Basic nodes

- **Sequence**: runs children in order, fails if any child fails
- **Selector**: tries children in order, succeeds if any child succeeds
- **Action**: executes a function, returns SUCCESS/FAILURE/RUNNING
- **Condition**: checks a boolean, returns SUCCESS/FAILURE

### Example: patrol behavior

```python
from behavior_tree import Sequence, Selector, Action, Condition, Status

def patrol():
    print("Patrolling")
    return Status.SUCCESS

def see_threat():
    return False

def alert():
    print("Alert!")
    return Status.SUCCESS

tree = Selector([
    Sequence([
        Condition(see_threat, name="Threat check"),
        Action(alert, name="Alert"),
    ]),
    Action(patrol, name="Patrol"),
])

tree.tick()  # → SUCCESS (patrols because no threat)
```

### Decorators

- **Inverter**: flips SUCCESS ↔ FAILURE
- **Repeater**: repeats child N times or until failure

### Parallel execution

```python
from behavior_tree import Parallel, Action, Status

tree = Parallel([
    Action(lambda: Status.SUCCESS, name="Task 1"),
    Action(lambda: Status.SUCCESS, name="Task 2"),
], success_threshold=2)

tree.tick()  # → SUCCESS (both tasks succeeded)
```

## Tests

```bash
python -m pytest tests/
```

Six tests covering core node types.

## License

Apache 2.0. See [LICENSE](LICENSE).
