"""Bags physical attribute prompt — tool-use mode."""


def build_bags_prompt(highlighted_item_description: str, subcategory: str) -> str:
    return f"""You are a fashion attribute specialist. Analyze the highlighted item in this image and fill in all fields in the tool.

FOCUS ON: {highlighted_item_description}
SUBCATEGORY: {subcategory}

Guidelines:
- bag_size_category: estimate from proportions relative to the model's body. "mini" fits a phone only; "oversized" is larger than an A4 sheet.
- bag_strap_count: count distinct strap attachment points. "convertible" if the strap is detachable and the bag has multiple carry options.
- bag_lining_material: use "not_visible" if the bag is closed and lining cannot be assessed.
- bag_logo_visibility: "prominent" if the logo is large or repeated across the surface; "subtle" if it is embossed or small.
"""
