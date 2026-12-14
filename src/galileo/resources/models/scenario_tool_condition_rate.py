from enum import Enum


class ScenarioToolConditionRate(str, Enum):
    ALL = "all"
    HALF = "half"
    THIRD = "third"

    def __str__(self) -> str:
        return str(self.value)
