from enum import Enum


class ScenarioOrigin(str, Enum):
    AGENT_INTENT = "agent_intent"
    MANUAL = "manual"
    YAML = "yaml"

    def __str__(self) -> str:
        return str(self.value)
