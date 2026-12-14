from enum import Enum


class RecommendedModelPurpose(str, Enum):
    AGENT_INTENT = "agent_intent"
    AI_ASSISTANT = "ai_assistant"
    AUTOTUNE = "autotune"
    CUSTOM_METRIC_AUTOGEN = "custom_metric_autogen"
    CUSTOM_METRIC_JUDGE = "custom_metric_judge"
    GENAI_LENS_SUGGESTIONS = "genai_lens_suggestions"
    SIGNALS = "signals"
    SIGNALS_V2 = "signals_v2"

    def __str__(self) -> str:
        return str(self.value)
