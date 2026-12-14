from enum import Enum


class IntegrationProvider(str, Enum):
    ANTHROPIC = "anthropic"
    AWS_BEDROCK = "aws_bedrock"
    AWS_SAGEMAKER = "aws_sagemaker"
    AZURE = "azure"
    CUSTOM = "custom"
    DATABRICKS = "databricks"
    LUNA = "luna"
    MISTRAL = "mistral"
    NVIDIA = "nvidia"
    OPENAI = "openai"
    TYPESAFE = "typesafe"
    VERTEX_AI = "vertex_ai"
    WRITER = "writer"

    def __str__(self) -> str:
        return str(self.value)
