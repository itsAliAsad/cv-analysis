"""
Layer 0: Classifier
Determines category, subcategory, and produces highlighted_item_description.
Uses product title and scraped description alongside the image so that
"palazzo trousers" images (where the model also wears a blouse) route correctly.
"""

from config import MDSTConfig
from schemas.classifier import ClassifierResult
from utils.bedrock_client import BedrockClient
from utils.image_utils import load_image_bytes
from utils.parsing import parse_flat_response, safe_float
from utils.retry import with_retry
from prompts.classifier_prompt import build_classifier_prompt


def run(
    image_path: str,
    product_title: str,
    scraped_description: str,
    config: MDSTConfig,
    client: BedrockClient,
) -> ClassifierResult:
    return _run_with_retry(image_path, product_title, scraped_description, config, client)


@with_retry(max_retries=3)
def _run_with_retry(
    image_path: str,
    product_title: str,
    scraped_description: str,
    config: MDSTConfig,
    client: BedrockClient,
) -> ClassifierResult:
    img_bytes, img_fmt = load_image_bytes(image_path, config.max_image_size)
    prompt = build_classifier_prompt(product_title, scraped_description)
    raw = client.converse(
        model_id=config.classifier_model_id,
        image_bytes=img_bytes,
        image_format=img_fmt,
        prompt=prompt,
    )
    parsed = parse_flat_response(raw)
    return ClassifierResult(
        category=parsed.get("CATEGORY", "top").lower().strip(),
        subcategory=parsed.get("SUBCATEGORY", "other").lower().strip(),
        highlighted_item_description=parsed.get("HIGHLIGHTED_ITEM_DESCRIPTION", ""),
        classifier_confidence=safe_float(parsed.get("CLASSIFIER_CONFIDENCE", "0.5")),
        classifier_notes=parsed.get("CLASSIFIER_NOTES", ""),
    )
