"""Outerwear physical attribute prompt — tool-use mode."""


def build_outerwear_prompt(highlighted_item_description: str, subcategory: str) -> str:
    return f"""You are a fashion attribute specialist. Analyze the highlighted item in this image and fill in all fields in the tool.

FOCUS ON: {highlighted_item_description}
SUBCATEGORY: {subcategory}

Guidelines:
- outerwear_insulation: assess from visible padding, quilting stitching, or fleece texture. Use "none" for unpadded woven pieces.
- outerwear_lining: assess from how the inner hem falls. "unclear" is acceptable if the lining is not visible.
- outerwear_structure: "structured" has visible interfacing or strong silhouette (blazer). "unstructured" drapes freely (cardigan).
"""
