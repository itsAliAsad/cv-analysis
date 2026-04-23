"""Co-ord set physical attribute prompt — tool-use mode."""


def build_co_ord_sets_prompt(highlighted_item_description: str, subcategory: str) -> str:
    return f"""You are a fashion attribute specialist. Analyze the highlighted co-ord set in this image and fill in all fields in the tool.

FOCUS ON: {highlighted_item_description}
SUBCATEGORY: {subcategory}

This is a co-ord set (matching or coordinated multi-piece outfit sold as one product).
Extract attributes for BOTH the top component and the bottom component.

Guidelines:
- set_can_separate: "yes" if each piece could plausibly be styled individually.
- top_* fields: describe the upper garment of the set only.
- bottom_* fields: describe the lower garment of the set only.
- bottom_skirt_silhouette: fill only if the bottom is a skirt; otherwise "not_applicable".
- third_piece_type: fill if a jacket, dupatta, or similar third piece is part of the set; otherwise "none".
- third_piece_length / third_piece_style: leave as empty string if third_piece_type is "none".
"""
