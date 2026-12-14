from enum import Enum


class ScenarioPassThreshold(str, Enum):
    GREEN = "green"
    YELLOW = "yellow"

    def __str__(self) -> str:
        return str(self.value)
