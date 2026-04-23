"""
Layer 1 — Physical Attributes: Modest Wear
Uses converse_with_tool() so Bedrock enforces the Pydantic Literal types
at inference time. The model cannot return a value outside the allowed enum.
"""

from config import MDSTConfig
from schemas.physical.modest_wear import ModestWearPhysicalAttributes
from utils.bedrock_client import BedrockClient
from utils.image_utils import load_image_bytes
from utils.parsing import build_tool_schema
from utils.retry import with_retry
from prompts.physical.modest_wear_prompt import build_modest_wear_prompt

_SCHEMA = build_tool_schema(ModestWearPhysicalAttributes)


def run(
    image_path: str,
    highlighted_item_description: str,
    subcategory: str,
    config: MDSTConfig,
    client: BedrockClient,
) -> ModestWearPhysicalAttributes:
    return _run_with_retry(
        image_path, highlighted_item_description, subcategory, config, client
    )


@with_retry(max_retries=3)
def _run_with_retry(
    image_path: str,
    highlighted_item_description: str,
    subcategory: str,
    config: MDSTConfig,
    client: BedrockClient,
) -> ModestWearPhysicalAttributes:
    img_bytes, img_fmt = load_image_bytes(image_path, config.max_image_size)
    prompt = build_modest_wear_prompt(highlighted_item_description, subcategory)
    data = client.converse_with_tool(
        model_id=config.physical_model_id,
        image_bytes=img_bytes,
        image_format=img_fmt,
        prompt=prompt,
        tool_name="modest_wear_physical_attributes",
        tool_description="Extract physical attributes of the highlighted modest wear or abaya.",
        json_schema=_SCHEMA,
    )
    return ModestWearPhysicalAttributes.model_validate(data)
