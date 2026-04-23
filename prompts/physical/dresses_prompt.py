"""Dresses physical attribute prompt — tool-use mode."""


def build_dresses_prompt(highlighted_item_description: str, subcategory: str) -> str:
    return f"""You are a fashion attribute specialist. Analyze the highlighted item in this image and fill in all fields in the tool.

FOCUS ON: {highlighted_item_description}
SUBCATEGORY: {subcategory}

Guidelines:
- Assess only the dress described above, not the model's accessories or layering pieces.
- dress_lining: assess from fabric opacity and how the skirt falls. If not determinable, use "unclear".
- dress_back_style: if the back is not visible in this image, use "not_applicable".
"""
