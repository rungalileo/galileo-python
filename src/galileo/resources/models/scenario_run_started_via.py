from enum import Enum


class ScenarioRunStartedVia(str, Enum):
    CI = "ci"
    LOCAL = "local"

    def __str__(self) -> str:
        return str(self.value)
