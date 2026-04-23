"""
Layer 2: Modesty Extraction
Universal modesty assessment, type-aware.
Skipped (returns null-filled schema) for: bag, footwear, accessory.

Uses converse_with_tool() — Literal types in ModestyAttributes are enforced
at inference time. The model cannot output a value outside the defined enums.

Note: modesty_criteria_met and modesty_criteria_failed are free-text pipe-delimited
lists (no Literal constraint) — these remain as strings and are validated only
for length/type, not for specific values.
"""

from config import MDSTConfig
from schemas.modesty import ModestyAttributes
from utils.bedrock_client import BedrockClient
from utils.image_utils import load_image_bytes
from utils.parsing import build_tool_schema
from utils.retry import with_retry
from prompts.modesty_prompt import build_modesty_prompt

_SKIP_CATEGORIES = {"bag", "footwear", "accessory"}

_SCHEMA = build_tool_schema(
    ModestyAttributes,
    extra_exclude={"modesty_confidence"},
)


def run(
    image_path: str,
    highlighted_item_description: str,
    category: str,
    subcategory: str,
    config: MDSTConfig,
    client: BedrockClient,
) -> ModestyAttributes:
    if category in _SKIP_CATEGORIES:
        return ModestyAttributes()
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
) -> ModestyAttributes:
    img_bytes, img_fmt = load_image_bytes(image_path, config.max_image_size)
    prompt = build_modesty_prompt(highlighted_item_description, category, subcategory)
    data = client.converse_with_tool(
        model_id=config.modesty_model_id,
        image_bytes=img_bytes,
        image_format=img_fmt,
        prompt=prompt,
        tool_name="modesty_attributes",
        tool_description="Assess the modesty attributes of the highlighted garment.",
        json_schema=_SCHEMA,
    )
    return ModestyAttributes.model_validate(data)
