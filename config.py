from pydantic import Field
from pydantic_settings import BaseSettings


_HAIKU = "us.anthropic.claude-haiku-4-5-20251001-v1:0"


class MDSTConfig(BaseSettings):
    aws_region: str = "us-east-1"

    classifier_model_id: str = _HAIKU
    physical_model_id: str = _HAIKU
    modesty_model_id: str = _HAIKU
    style_model_id: str = _HAIKU

    max_tokens: int = 2048
    temperature: float = 0.0
    max_image_size: int = 1024

    max_retries: int = 3
    retry_backoff_base: int = 2

    output_dir: str = "./output"
    checkpoint_file: str = "./output/.checkpoint.json"

    class Config:
        env_prefix = "MDST_"
