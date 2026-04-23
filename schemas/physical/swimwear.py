from typing import Literal
from pydantic import BaseModel


class SwimwearPhysicalAttributes(BaseModel):
    swimwear_type: Literal[
        "bikini", "one_piece_swimsuit", "tankini", "burkini",
        "swim_shorts", "modest_one_piece", "rash_guard_set", "other",
    ] = "other"
    swimwear_coverage_level: Literal[
        "minimal", "moderate", "full", "ultra_full"
    ] = "moderate"
    swimwear_top_style: Literal[
        "triangle", "bandeau", "halter", "sporty",
        "one_piece_bodice", "not_applicable",
    ] = "not_applicable"
    swimwear_bottom_style: Literal[
        "brief", "hipster", "boyshort", "skirt",
        "full_pant", "not_applicable",
    ] = "not_applicable"
    swimwear_neckline: Literal[
        "v_neck", "scoop", "crew", "halter", "off_shoulder",
        "high_neck", "not_applicable",
    ] = "not_applicable"
    swimwear_back_style: Literal[
        "open", "racerback", "crossback", "full_coverage",
        "tie_back", "not_applicable",
    ] = "not_applicable"
    swimwear_uv_protection: Literal["yes", "no", "unclear"] = "unclear"
    swimwear_burkini_cap_included: Literal["yes", "no", "not_applicable"] = "not_applicable"
    swimwear_sleeve_length: Literal[
        "full", "three_quarter", "short", "sleeveless", "not_applicable"
    ] = "not_applicable"
    physical_confidence: float = 0.0
