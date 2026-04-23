"""Footwear physical attribute prompt — tool-use mode."""


def build_footwear_prompt(highlighted_item_description: str, subcategory: str) -> str:
    return f"""You are a fashion attribute specialist. Analyze the highlighted item in this image and fill in all fields in the tool.

FOCUS ON: {highlighted_item_description}
SUBCATEGORY: {subcategory}

Guidelines:
- footwear_heel_type and footwear_heel_height: use "not_applicable" only for flat footwear with no distinguishable heel (flip-flops, ballet flats).
- footwear_ankle_coverage: "none" for shoes that end below the ankle bone.
- footwear_sole_type: infer from visible sole edge material and thickness.
- footwear_material: assess the upper material only, not the sole.
"""
