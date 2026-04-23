from typing import Literal
from pydantic import BaseModel


class OuterwearPhysicalAttributes(BaseModel):
    outerwear_type: Literal[
        "blazer", "jacket", "coat", "cardigan", "puffer",
        "trench_coat", "vest_outerwear", "cape", "other",
    ] = "other"
    outerwear_collar: Literal[
        "lapel", "notch", "shawl", "mandarin", "hood",
        "turtleneck", "none", "not_applicable",
    ] = "not_applicable"
    outerwear_closure: Literal[
        "button", "zip", "double_breasted", "open_front",
        "belt", "hook_eye", "not_applicable",
    ] = "not_applicable"
    outerwear_length: Literal[
        "hip", "mid_thigh", "knee", "midi", "maxi", "not_applicable"
    ] = "not_applicable"
    outerwear_lining: Literal[
        "fully_lined", "partially_lined", "unlined", "unclear"
    ] = "unclear"
    outerwear_insulation: Literal[
        "padded", "quilted", "fleece", "down", "none", "unclear"
    ] = "unclear"
    outerwear_fit: Literal[
        "slim", "regular", "oversized", "boxy", "not_applicable"
    ] = "not_applicable"
    outerwear_structure: Literal[
        "structured", "semi_structured", "unstructured"
    ] = "semi_structured"
    outerwear_sleeve_length: Literal[
        "full", "three_quarter", "short", "sleeveless", "not_applicable"
    ] = "not_applicable"
    physical_confidence: float = 0.0
