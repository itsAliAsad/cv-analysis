from typing import Literal
from pydantic import BaseModel


class ActivewearPhysicalAttributes(BaseModel):
    activewear_type: Literal[
        "sports_top", "sports_bottom", "tracksuit", "sports_dress",
        "rash_guard", "sports_bra", "leggings_activewear", "other",
    ] = "other"
    activewear_fit: Literal[
        "compression", "fitted", "regular", "loose", "not_applicable"
    ] = "not_applicable"
    activewear_waistband: Literal[
        "high_waist", "mid_waist", "low_waist", "not_applicable"
    ] = "not_applicable"
    activewear_length: Literal[
        "full", "ankle", "cropped", "shorts", "not_applicable"
    ] = "not_applicable"
    activewear_neckline: Literal[
        "crew", "v_neck", "mock_neck", "racerback", "not_applicable"
    ] = "not_applicable"
    activewear_sleeve_length: Literal[
        "full", "three_quarter", "short", "sleeveless", "not_applicable"
    ] = "not_applicable"
    activewear_moisture_wicking: Literal["yes", "no", "unclear"] = "unclear"
    activewear_compression_level: Literal[
        "high", "medium", "light", "none", "unclear"
    ] = "unclear"
    activewear_sport_type: Literal[
        "yoga", "running", "gym", "cycling", "swimming",
        "team_sport", "general", "unclear",
    ] = "unclear"
    physical_confidence: float = 0.0
