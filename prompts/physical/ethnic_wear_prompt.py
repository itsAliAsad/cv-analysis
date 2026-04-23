"""Ethnic wear physical attribute prompt — tool-use mode."""


def build_ethnic_wear_prompt(highlighted_item_description: str, subcategory: str) -> str:
    return f"""You are a fashion attribute specialist with expertise in South Asian and East Asian traditional wear. Analyze the highlighted item in this image and fill in all fields in the tool.

FOCUS ON: {highlighted_item_description}
SUBCATEGORY: {subcategory}

Guidelines:
- ethnic_set_components: identify which pieces of the set are visible or implied by the product.
- ethnic_embroidery_technique: identify from visible stitch patterns. Use "none" if embroidery is absent.
- ethnic_region: infer from embroidery style, silhouette, and fabric. Use "global" if it crosses regional styles.
- Fields not applicable to the specific garment type (e.g. ethnic_salwar_type for a saree) should be "not_applicable".
"""
