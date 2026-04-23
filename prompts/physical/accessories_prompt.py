"""Accessories physical attribute prompt — tool-use mode."""


def build_accessories_prompt(highlighted_item_description: str, subcategory: str) -> str:
    return f"""You are a fashion attribute specialist. Analyze the highlighted item in this image and fill in all fields in the tool.

FOCUS ON: {highlighted_item_description}
SUBCATEGORY: {subcategory}

Guidelines:
- Fill only the fields relevant to the accessory_type you identify. All other conditional fields should be "not_applicable".
- jewelry_style: "statement" for large, bold, or highly embellished pieces; "delicate" for fine, thin, or minimal designs.
- hijab_style: identify the draping method from the fabric wrap and pin placement.
- sunglasses_frame: identify the overall frame shape from the lens outline.
"""
