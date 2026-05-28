"""Action and condition leaf nodes."""

from __future__ import annotations
from typing import Callable
from .nodes import Node, Status


class Action(Node):
    """Leaf node that executes a function."""

    def __init__(self, func: Callable[[], Status], name: str = "Action"):
        super().__init__(name)
        self.func = func

    def tick(self) -> Status:
        self.status = self.func()
        return self.status


class Condition(Node):
    """Leaf node that checks a boolean condition."""

    def __init__(self, func: Callable[[], bool], name: str = "Condition"):
        super().__init__(name)
        self.func = func

    def tick(self) -> Status:
        result = self.func()
        self.status = Status.SUCCESS if result else Status.FAILURE
        return self.status
