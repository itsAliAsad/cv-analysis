"""Activewear physical attribute prompt — tool-use mode."""


def build_activewear_prompt(highlighted_item_description: str, subcategory: str) -> str:
    return f"""You are a fashion attribute specialist with expertise in sportswear. Analyze the highlighted item in this image and fill in all fields in the tool.

FOCUS ON: {highlighted_item_description}
SUBCATEGORY: {subcategory}

Guidelines:
- activewear_compression_level: "high" for visible compression panels or tight-fit performance fabric; "light" for relaxed athletic fit.
- activewear_moisture_wicking: infer from fabric sheen, mesh panels, or visible performance branding. Use "unclear" if not determinable.
- activewear_sport_type: choose the most specific match. Use "general" for multipurpose gym wear.
"""
