"""Modest wear / abaya physical attribute prompt — tool-use mode."""


def build_modest_wear_prompt(highlighted_item_description: str, subcategory: str) -> str:
    return f"""You are a fashion attribute specialist with expertise in modest and Islamic fashion. Analyze the highlighted item in this image and fill in all fields in the tool.

FOCUS ON: {highlighted_item_description}
SUBCATEGORY: {subcategory}

Guidelines:
- abaya_opening_style: "closed" means no front opening, worn overhead. "open_front" has a full-length front gap.
- abaya_split_placement: only fill if abaya_split_present is "yes".
- abaya_under_compatibility: assess from the silhouette — a very fitted abaya may only suit slim under-garments.
- abaya_cultural_origin: infer from design details (embroidery style, cut, neckline).
- Fields prefixed "abaya_" apply equally to kaftan and jalabiya — assess them for the actual garment type.
"""
