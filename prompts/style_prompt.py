"""
Style layer prompt — tool-use mode.
Enum-constrained fields are enforced by the tool schema.
Free-text fields (one_line_description, fabric_name, etc.) use plain guidance.
"""

_OCCASION_RULES = """
Occasion scoring rules (all occasion fields are floats 0.0–1.0):
- swimwear purpose: set occ_beach_pool and occ_resort_vacation high. All office/religious/formal occasions must be 0.0.
- activewear purpose: set occ_gym_workout, occ_sports_event, occ_outdoor_event high. Office/formal/religious = 0.0.
- loungewear purpose: set occ_home_lounging and occ_work_from_home high. All public-facing occasions = 0.0.
- Coverage alone does NOT qualify a garment for religious/formal occasions — purpose and cultural category must also match.
- A garment appropriate for occ_friday_prayer must also be appropriate for occ_religious_gathering.
"""


def build_style_prompt(
    highlighted_item_description: str,
    category: str,
    subcategory: str,
) -> str:
    return f"""You are a fashion style analyst. Analyze the highlighted item in this image and fill in all fields in the tool.

FOCUS ON: {highlighted_item_description}
CATEGORY: {category} / {subcategory}

{_OCCASION_RULES}

Guidelines:
- style_aesthetic_tags: pipe-delimited string of 2–4 tags, e.g. "quiet_luxury|minimalist". Use "none" if no aesthetic is clearly identifiable.
- embellishment_types: pipe-delimited string, e.g. "embroidery|lace_trim". Use empty string if none.
- color_dominant_1/2/3: specific color names (navy, blush, charcoal, sage, oxblood). Leave color_dominant_2 and color_dominant_3 empty if fewer than 2/3 dominant colors are present.
- one_line_description: factual merchant-neutral summary 15–25 words. No marketing language ("stunning", "must-have").
- occasions nested object: fill all 30 occasion float fields. Most will be 0.0 — only raise a score if the garment genuinely suits that occasion.
"""
