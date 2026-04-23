"""
Columns present in every row of every subcategory CSV.
Scrape metadata + classifier output + pipeline metadata.
"""

from pydantic import BaseModel, Field


class UniversalFields(BaseModel):
    # --- Scrape metadata ---
    product_id: str
    product_title: str
    product_url: str = ""
    scraped_description: str = ""
    image_path: str

    # --- Classifier output ---
    category: str
    subcategory: str
    highlighted_item_description: str
    classifier_confidence: float = Field(ge=0.0, le=1.0)

    # --- Pipeline metadata ---
    analysis_timestamp: str = ""
    model_used_classifier: str = ""
    model_used_physical: str = ""
    model_used_modesty: str = ""
    model_used_style: str = ""
    overall_confidence: float = Field(default=0.0, ge=0.0, le=1.0)
    processing_errors: str = ""
