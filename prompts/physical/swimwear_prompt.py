"""Swimwear physical attribute prompt — tool-use mode."""


def build_swimwear_prompt(highlighted_item_description: str, subcategory: str) -> str:
    return f"""You are a fashion attribute specialist with expertise in swimwear including modest swimwear. Analyze the highlighted item in this image and fill in all fields in the tool.

FOCUS ON: {highlighted_item_description}
SUBCATEGORY: {subcategory}

Guidelines:
- swimwear_burkini_cap_included: "yes" only if a head-covering cap is attached or included as part of the set. "not_applicable" for non-burkini swimwear.
- swimwear_top_style and swimwear_bottom_style: use "not_applicable" for one-piece swimsuits where top and bottom are not separable.
- swimwear_uv_protection: infer from visible UPF labelling, rash guard fabric, or dense weave. Use "unclear" if not determinable.
- swimwear_coverage_level: "ultra_full" for burkinis and full-length modest swimwear with head covering.
"""
