"""Behavior tree runner."""

from __future__ import annotations
from .nodes import Node, Status


class BehaviorTree:
    """Manages and ticks a behavior tree root node."""

    def __init__(self, root: Node):
        self.root = root
        self.status = Status.FAILURE

    def tick(self) -> Status:
        """Execute one tick of the tree."""
        self.status = self.root.tick()
        return self.status

    def reset(self):
        """Reset the entire tree."""
        self.root.reset()
        self.status = Status.FAILURE
