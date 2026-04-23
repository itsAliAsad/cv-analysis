from typing import Literal, Optional
from pydantic import BaseModel


class TopsPhysicalAttributes(BaseModel):
    top_type: Literal[
        "tshirt", "shirt", "blouse", "polo", "hoodie", "sweatshirt",
        "tank", "crop_top", "bodysuit", "tunic", "vest_top", "other",
    ] = "other"
    top_neckline_style: Literal[
        "v_neck", "scoop", "crew", "boat", "halter", "turtle", "mock",
        "high_collar", "cowl", "square", "keyhole", "off_shoulder",
        "collared", "sweetheart", "not_applicable",
    ] = "not_applicable"
    top_neckline_height: Literal["high", "medium", "low", "unclear"] = "unclear"
    top_sleeve_style: Literal[
        "cap", "puff", "bishop", "bell", "dolman", "raglan", "flutter",
        "balloon", "lantern", "straight", "tapered", "sleeveless", "not_applicable",
    ] = "not_applicable"
    top_sleeve_length: Literal[
        "full", "three_quarter", "short", "sleeveless", "cap", "not_applicable"
    ] = "not_applicable"
    top_length: Literal[
        "waist", "hip", "mid_thigh", "knee", "longer", "not_applicable"
    ] = "not_applicable"
    top_fit: Literal[
        "tight", "regular", "oversized", "boxy", "not_applicable"
    ] = "not_applicable"
    top_shoulder_style: Literal[
        "natural", "drop", "structured", "padded", "puffed",
        "off_shoulder", "not_applicable",
    ] = "not_applicable"
    top_hem_style: Literal[
        "straight", "curved", "asymmetric", "high_low", "ruffled",
        "raw", "scalloped", "not_applicable",
    ] = "not_applicable"
    top_closure_type: Literal[
        "button", "zip", "pullover", "tie", "open_front",
        "hook_eye", "not_applicable",
    ] = "not_applicable"
    top_pocket_style: Literal[
        "none", "patch", "slit", "kangaroo", "chest", "not_applicable"
    ] = "not_applicable"
    top_waistline: Literal[
        "defined", "none", "elastic", "tied", "belted", "not_applicable"
    ] = "not_applicable"
    top_construction: Literal[
        "pleated", "ruched", "smocked", "shirred", "draped", "none"
    ] = "none"
    physical_confidence: float = 0.0
