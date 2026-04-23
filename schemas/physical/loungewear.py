from typing import Literal
from pydantic import BaseModel


class LoungewearPhysicalAttributes(BaseModel):
    loungewear_type: Literal[
        "pajama_set", "house_dress", "robe", "lounge_set",
        "nightgown", "sleep_shirt", "other",
    ] = "other"
    loungewear_top_style: Literal[
        "button_front", "pullover", "cami", "robe_top", "not_applicable"
    ] = "not_applicable"
    loungewear_bottom_style: Literal[
        "full_pant", "cropped_pant", "shorts", "skirt", "not_applicable"
    ] = "not_applicable"
    loungewear_sleeve_length: Literal[
        "full", "three_quarter", "short", "sleeveless", "not_applicable"
    ] = "not_applicable"
    loungewear_length: Literal[
        "full", "ankle", "midi", "knee", "short", "not_applicable"
    ] = "not_applicable"
    loungewear_closure: Literal[
        "button_front", "zip", "pullover", "tie", "not_applicable"
    ] = "not_applicable"
    loungewear_warmth: Literal[
        "warm", "lightweight", "mid_weight", "unclear"
    ] = "unclear"
    physical_confidence: float = 0.0
