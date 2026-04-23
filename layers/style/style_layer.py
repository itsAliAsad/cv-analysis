"""
Layer 3: Style & Aesthetic
Uses converse_with_tool() — enum-constrained fields (trend_alignment,
color_family, pattern_family, etc.) are enforced at inference time.
OccasionSuitability floats are bounded to [0.0, 1.0] via min/max in the schema.
Free-text fields (one_line_description, fabric_name, etc.) have no enum
constraint by design and are validated only for type (string).
"""

from config import MDSTConfig
from schemas.style import StyleAttributes, OccasionSuitability
from utils.bedrock_client import BedrockClient
from utils.image_utils import load_image_bytes
from utils.parsing import build_tool_schema
from utils.retry import with_retry
from prompts.style_prompt import build_style_prompt

_SCHEMA = build_tool_schema(
    StyleAttributes,
    extra_exclude={"style_confidence"},
)


def run(
    image_path: str,
    highlighted_item_description: str,
    category: str,
    subcategory: str,
    config: MDSTConfig,
    client: BedrockClient,
) -> StyleAttributes:
    return _run_with_retry(
        image_path, highlighted_item_description,
        category, subcategory, config, client,
    )


@with_retry(max_retries=3)
def _run_with_retry(
    image_path: str,
    highlighted_item_description: str,
    category: str,
    subcategory: str,
    config: MDSTConfig,
    client: BedrockClient,
) -> StyleAttributes:
    img_bytes, img_fmt = load_image_bytes(image_path, config.max_image_size)
    prompt = build_style_prompt(highlighted_item_description, category, subcategory)
    data = client.converse_with_tool(
        model_id=config.style_model_id,
        image_bytes=img_bytes,
        image_format=img_fmt,
        prompt=prompt,
        tool_name="style_attributes",
        tool_description="Extract style, colour, pattern, fabric, occasions, and aesthetic attributes of the highlighted garment.",
        json_schema=_SCHEMA,
    )
    return StyleAttributes.model_validate(data)
