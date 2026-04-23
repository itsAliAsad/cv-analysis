"""
Co-ord set schema: one row per product, capturing both components.
The physical layer prompt extracts top and bottom attributes in a single call.
"""

from typing import Literal, Optional
from pydantic import BaseModel


class CoOrdSetPhysicalAttributes(BaseModel):
    # --- Set level ---
    set_type: Literal["two_piece", "three_piece"] = "two_piece"
    set_components: Literal[
        "top_bottom", "top_skirt", "top_palazzo", "shirt_trouser",
        "top_bottom_dupatta", "top_bottom_jacket", "other",
    ] = "other"
    set_can_separate: Literal["yes", "no", "unclear"] = "unclear"
    set_coordination: Literal[
        "matching_fabric", "complementary", "contrast", "tonal", "unclear"
    ] = "unclear"

    # --- Top component ---
    top_type: Literal[
        "blouse", "shirt", "crop", "corset", "kurti", "bodysuit",
        "tank", "puff_sleeve_top", "other",
    ] = "other"
    top_neckline_style: Literal[
        "v_neck", "scoop", "crew", "boat", "halter", "turtle", "mock",
        "high_collar", "cowl", "square", "keyhole", "off_shoulder",
        "collared", "sweetheart", "not_applicable",
    ] = "not_applicable"
    top_sleeve_style: Literal[
        "cap", "puff", "bell", "straight", "sleeveless",
        "flutter", "not_applicable",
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
    top_hem_style: Literal[
        "straight", "curved", "asymmetric", "ruffled", "raw", "not_applicable"
    ] = "not_applicable"
    top_closure: Literal[
        "button", "zip", "pullover", "tie", "hook_eye", "not_applicable"
    ] = "not_applicable"

    # --- Bottom component ---
    bottom_type: Literal[
        "trousers", "skirt", "shorts", "palazzo", "lehenga_skirt",
        "culottes", "joggers", "other",
    ] = "other"
    bottom_rise: Literal["high", "mid", "low", "unclear"] = "unclear"
    bottom_leg_shape: Literal[
        "straight", "tapered", "flared", "wide_leg", "skinny",
        "not_applicable",
    ] = "not_applicable"
    bottom_length: Literal[
        "full", "ankle", "midi", "knee", "above_knee", "short", "not_applicable"
    ] = "not_applicable"
    bottom_waistline: Literal[
        "elastic", "flat_front", "belted", "paperbag",
        "drawstring", "smocked", "not_applicable",
    ] = "not_applicable"
    bottom_closure: Literal[
        "zip", "button", "elastic", "drawstring", "hook_eye", "not_applicable"
    ] = "not_applicable"
    bottom_skirt_silhouette: Literal[
        "a_line", "pencil", "pleated", "tiered", "circular", "not_applicable"
    ] = "not_applicable"

    # --- Third piece (if present) ---
    third_piece_type: Literal[
        "dupatta", "jacket", "blazer", "cardigan", "cape", "none"
    ] = "none"
    third_piece_length: str = ""
    third_piece_style: str = ""

    physical_confidence: float = 0.0
