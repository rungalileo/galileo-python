from enum import Enum


class LeftOutReason(str, Enum):
    CHILD_OF_LEAF_SPAN = "child_of_leaf_span"
    NO_TRACE_ROW = "no_trace_row"
    UNREACHABLE = "unreachable"

    def __str__(self) -> str:
        return str(self.value)
