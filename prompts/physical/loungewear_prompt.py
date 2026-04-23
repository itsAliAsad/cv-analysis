"""Loungewear physical attribute prompt — tool-use mode."""


def build_loungewear_prompt(highlighted_item_description: str, subcategory: str) -> str:
    return f"""You are a fashion attribute specialist. Analyze the highlighted item in this image and fill in all fields in the tool.

FOCUS ON: {highlighted_item_description}
SUBCATEGORY: {subcategory}

Guidelines:
- loungewear_top_style and loungewear_bottom_style: use "not_applicable" if this is a one-piece item (robe, house dress, nightgown).
- loungewear_warmth: "warm" for fleece, flannel, or quilted fabrics; "lightweight" for thin cotton, satin, or viscose.
- loungewear_closure: "pullover" if there is no front opening.
"""
