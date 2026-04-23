"""Bottoms physical attribute prompt — tool-use mode."""


def build_bottoms_prompt(highlighted_item_description: str, subcategory: str) -> str:
    return f"""You are a fashion attribute specialist. Analyze the highlighted item in this image and fill in all fields in the tool.

FOCUS ON: {highlighted_item_description}
SUBCATEGORY: {subcategory}

Guidelines:
- Assess only the garment described above.
- bottom_denim_wash and bottom_distressing: use "not_applicable" for non-denim fabrics.
- bottom_skirt_silhouette: use "not_applicable" for non-skirt bottoms.
- bottom_leg_shape and bottom_leg_opening: use "not_applicable" for skirts.
- Use "unclear" when an attribute is visible but ambiguous.
"""
