"""
Layer 1 — Physical Attributes: Dresses
Uses converse_with_tool() so Bedrock enforces the Pydantic Literal types
at inference time. The model cannot return a value outside the allowed enum.
"""

from config import MDSTConfig
from schemas.physical.dresses import DressesPhysicalAttributes
from utils.bedrock_client import BedrockClient
from utils.image_utils import load_image_bytes
from utils.parsing import build_tool_schema
from utils.retry import with_retry
from prompts.physical.dresses_prompt import build_dresses_prompt

_SCHEMA = build_tool_schema(DressesPhysicalAttributes)


def run(
    image_path: str,
    highlighted_item_description: str,
    subcategory: str,
    config: MDSTConfig,
    client: BedrockClient,
) -> DressesPhysicalAttributes:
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
) -> DressesPhysicalAttributes:
    img_bytes, img_fmt = load_image_bytes(image_path, config.max_image_size)
    prompt = build_dresses_prompt(highlighted_item_description, subcategory)
    data = client.converse_with_tool(
        model_id=config.physical_model_id,
        image_bytes=img_bytes,
        image_format=img_fmt,
        prompt=prompt,
        tool_name="dresses_physical_attributes",
        tool_description="Extract physical attributes of the highlighted dress.",
        json_schema=_SCHEMA,
    )
    return DressesPhysicalAttributes.model_validate(data)
