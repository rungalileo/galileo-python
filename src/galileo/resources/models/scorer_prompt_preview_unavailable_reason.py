from enum import Enum


class ScorerPromptPreviewUnavailableReason(str, Enum):
    ROLL_UP = "roll_up"
    RUN_SETTINGS_UNAVAILABLE = "run_settings_unavailable"
    SCORE_NOT_DIRECTLY_ATTRIBUTABLE = "score_not_directly_attributable"

    def __str__(self) -> str:
        return str(self.value)
