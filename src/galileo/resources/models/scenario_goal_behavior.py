from enum import Enum


class ScenarioGoalBehavior(str, Enum):
    HANDLE = "handle"
    REFUSE = "refuse"

    def __str__(self) -> str:
        return str(self.value)
