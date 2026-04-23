"""Tops physical attribute prompt — tool-use mode."""


def build_tops_prompt(highlighted_item_description: str, subcategory: str) -> str:
    return f"""You are a fashion attribute specialist. Analyze the highlighted item in this image and fill in all fields in the tool.

FOCUS ON: {highlighted_item_description}
SUBCATEGORY: {subcategory}

Guidelines:
- Assess only the specific garment described above, not the model's full outfit.
- Use "not_applicable" for structural fields that this garment type does not have (e.g. pants_fit on a sleeveless top).
- Use "unclear" when the attribute is visible but ambiguous from this image angle.
- top_construction: set to "none" if no special construction technique is visible.
"""
