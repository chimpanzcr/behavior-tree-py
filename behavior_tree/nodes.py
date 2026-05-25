"""Core node types for behavior trees."""

from __future__ import annotations
from enum import Enum
from typing import List, Callable


class Status(Enum):
    SUCCESS = "success"
    FAILURE = "failure"
    RUNNING = "running"


class Node:
    """Base class for all behavior tree nodes."""

    def __init__(self, name: str = "Node"):
        self.name = name
        self.status = Status.FAILURE

    def tick(self) -> Status:
        """Execute this node. Override in subclasses."""
        raise NotImplementedError

    def reset(self):
        """Reset node state."""
        self.status = Status.FAILURE


class Sequence(Node):
    """Executes children in order. Fails if any child fails."""

    def __init__(self, children: List[Node], name: str = "Sequence"):
        super().__init__(name)
        self.children = children
        self.current_index = 0

    def tick(self) -> Status:
        while self.current_index < len(self.children):
            child = self.children[self.current_index]
            status = child.tick()

            if status == Status.FAILURE:
                self.reset()
                return Status.FAILURE
            elif status == Status.RUNNING:
                return Status.RUNNING

            self.current_index += 1

        self.reset()
        return Status.SUCCESS

    def reset(self):
        super().reset()
        self.current_index = 0
        for child in self.children:
            child.reset()


class Selector(Node):
    """Tries children in order. Succeeds if any child succeeds."""

    def __init__(self, children: List[Node], name: str = "Selector"):
        super().__init__(name)
        self.children = children
        self.current_index = 0

    def tick(self) -> Status:
        while self.current_index < len(self.children):
            child = self.children[self.current_index]
            status = child.tick()

            if status == Status.SUCCESS:
                self.reset()
                return Status.SUCCESS
            elif status == Status.RUNNING:
                return Status.RUNNING

            self.current_index += 1

        self.reset()
        return Status.FAILURE

    def reset(self):
        super().reset()
        self.current_index = 0
        for child in self.children:
            child.reset()


class Parallel(Node):
    """Executes all children simultaneously. Configurable success threshold."""

    def __init__(self, children: List[Node], success_threshold: int = 1, name: str = "Parallel"):
        super().__init__(name)
        self.children = children
        self.success_threshold = success_threshold

    def tick(self) -> Status:
        success_count = 0
        failure_count = 0
        running_count = 0

        for child in self.children:
            status = child.tick()
            if status == Status.SUCCESS:
                success_count += 1
            elif status == Status.FAILURE:
                failure_count += 1
            elif status == Status.RUNNING:
                running_count += 1

        if success_count >= self.success_threshold:
            return Status.SUCCESS
        elif running_count > 0:
            return Status.RUNNING
        else:
            return Status.FAILURE

    def reset(self):
        super().reset()
        for child in self.children:
            child.reset()


class Inverter(Node):
    """Inverts child result: SUCCESS ↔ FAILURE."""

    def __init__(self, child: Node, name: str = "Inverter"):
        super().__init__(name)
        self.child = child

    def tick(self) -> Status:
        status = self.child.tick()
        if status == Status.SUCCESS:
            return Status.FAILURE
        elif status == Status.FAILURE:
            return Status.SUCCESS
        return Status.RUNNING

    def reset(self):
        super().reset()
        self.child.reset()


class Repeater(Node):
    """Repeats child N times or until failure."""

    def __init__(self, child: Node, max_repeats: int = -1, name: str = "Repeater"):
        super().__init__(name)
        self.child = child
        self.max_repeats = max_repeats
        self.repeat_count = 0

    def tick(self) -> Status:
        if self.max_repeats > 0 and self.repeat_count >= self.max_repeats:
            self.reset()
            return Status.SUCCESS

        status = self.child.tick()

        if status == Status.SUCCESS:
            self.repeat_count += 1
            self.child.reset()
            if self.max_repeats > 0 and self.repeat_count >= self.max_repeats:
                self.reset()
                return Status.SUCCESS
            return Status.RUNNING
        elif status == Status.FAILURE:
            self.reset()
            return Status.FAILURE

        return Status.RUNNING

    def reset(self):
        super().reset()
        self.repeat_count = 0
        self.child.reset()
