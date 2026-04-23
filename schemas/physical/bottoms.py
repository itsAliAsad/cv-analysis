from typing import Literal
from pydantic import BaseModel


class BottomsPhysicalAttributes(BaseModel):
    bottom_type: Literal[
        "trousers", "jeans", "shorts", "skirt", "leggings",
        "palazzo", "culottes", "joggers", "other",
    ] = "other"
    bottom_rise: Literal["high", "mid", "low", "unclear"] = "unclear"
    bottom_waistline: Literal[
        "elastic", "flat_front", "belted", "paperbag", "drawstring",
        "smocked", "zip_fly", "not_applicable",
    ] = "not_applicable"
    bottom_leg_shape: Literal[
        "straight", "tapered", "flared", "bootcut", "wide_leg",
        "skinny", "cigarette", "not_applicable",
    ] = "not_applicable"
    bottom_leg_opening: Literal[
        "narrow", "medium", "wide", "not_applicable"
    ] = "not_applicable"
    bottom_length: Literal[
        "full", "ankle", "midi", "knee", "above_knee", "short", "micro", "not_applicable"
    ] = "not_applicable"
    bottom_closure: Literal[
        "zip_fly", "button_fly", "elastic", "drawstring",
        "zip_side", "hook_eye", "not_applicable",
    ] = "not_applicable"
    bottom_pocket_style: Literal[
        "none", "side_seam", "patch", "cargo", "welt", "coin", "not_applicable"
    ] = "not_applicable"
    bottom_pleat_style: Literal[
        "flat", "single_pleat", "double_pleat", "knife_pleat", "none"
    ] = "none"
    bottom_denim_wash: Literal[
        "raw", "light", "medium", "dark", "acid", "black", "not_applicable"
    ] = "not_applicable"
    bottom_distressing: Literal[
        "none", "light", "medium", "heavy", "not_applicable"
    ] = "not_applicable"
    bottom_skirt_silhouette: Literal[
        "a_line", "pencil", "wrap", "pleated", "tiered",
        "circular", "mini", "not_applicable",
    ] = "not_applicable"
    physical_confidence: float = 0.0
