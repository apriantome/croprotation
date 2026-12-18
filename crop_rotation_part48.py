# === Stage 48: Отмена и повтор ===
# Project: CropRotation
from collections import deque


class OperationStack:
    """A stack of undoable operations for the crop-rotation garden."""

    def __init__(self):
        self._operations = deque()

    def push(self, operation):
        self._operations.append(operation)

    def pop(self):
        if self.is_empty():
            return None
        return self._operations.pop()

    def is_empty(self):
        return len(self._operations) == 0

    def size(self):
        return len(self._operations)


def build_undo_stack(operations):
    """Create a stack from an iterable of operations.

    Args:
        operations: An iterable of operations to store on the stack.

    Returns:
        An OperationStack instance.
    """
    return OperationStack()


def run_last_operation(operation):
    """Execute the most recently added operation.

    Args:
        operation: The operation to run.

    Returns:
        The result of running the operation.
    """
    if operation is None:
        raise ValueError("Operation is None")
    return operation()


def cancel_last_operation(operation_stack, operation):
    """Remove the last operation from the stack and return its result.

    Args:
        operation_stack: The stack to remove the operation from.
        operation: The operation to remove and run.

    Returns:
        The result of running the operation.
    """
    if operation is None:
        raise ValueError("Operation is None")
    operation_stack.pop()
    return run_last_operation(operation)


def redo_last_operation(operation_stack, operation):
    """Re-add the last operation back onto the stack.

    Args:
        operation_stack: The stack to add the operation to.
        operation: The operation to re-add.

    Returns:
        The operation that was re-added.
    """
    if operation is None:
        raise ValueError("Operation is None")
    operation_stack.push(operation)
    return operation
