"""
Layer 1 — Physical Attributes: Co Ord Sets
Uses converse_with_tool() so Bedrock enforces the Pydantic Literal types
at inference time. The model cannot return a value outside the allowed enum.
"""

from config import MDSTConfig
from schemas.physical.co_ord_sets import CoOrdSetPhysicalAttributes
from utils.bedrock_client import BedrockClient
from utils.image_utils import load_image_bytes
from utils.parsing import build_tool_schema
from utils.retry import with_retry
from prompts.physical.co_ord_sets_prompt import build_co_ord_sets_prompt

_SCHEMA = build_tool_schema(CoOrdSetPhysicalAttributes)


def run(
    image_path: str,
    highlighted_item_description: str,
    subcategory: str,
    config: MDSTConfig,
    client: BedrockClient,
) -> CoOrdSetPhysicalAttributes:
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
) -> CoOrdSetPhysicalAttributes:
    img_bytes, img_fmt = load_image_bytes(image_path, config.max_image_size)
    prompt = build_co_ord_sets_prompt(highlighted_item_description, subcategory)
    data = client.converse_with_tool(
        model_id=config.physical_model_id,
        image_bytes=img_bytes,
        image_format=img_fmt,
        prompt=prompt,
        tool_name="co_ord_set_physical_attributes",
        tool_description="Extract physical attributes of both components of the highlighted co-ord set.",
        json_schema=_SCHEMA,
    )
    return CoOrdSetPhysicalAttributes.model_validate(data)
