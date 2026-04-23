from typing import Literal
from pydantic import BaseModel


class BagsPhysicalAttributes(BaseModel):
    bag_type: Literal[
        "tote", "crossbody", "clutch", "backpack", "shoulder_bag",
        "bucket_bag", "satchel", "mini_bag", "wristlet", "hobo", "other",
    ] = "other"
    bag_size_category: Literal[
        "mini", "small", "medium", "large", "oversized"
    ] = "medium"
    bag_shape: Literal[
        "structured", "slouchy", "semi_structured", "boxy", "rounded"
    ] = "semi_structured"
    bag_strap_type: Literal[
        "top_handle", "shoulder", "crossbody", "chain",
        "backpack", "none", "not_applicable",
    ] = "not_applicable"
    bag_strap_count: Literal[
        "single", "double", "convertible", "detachable", "none"
    ] = "none"
    bag_closure: Literal[
        "zip", "magnetic_snap", "clasp", "open_top",
        "drawstring", "flap", "turn_lock",
    ] = "zip"
    bag_material: Literal[
        "leather", "vegan_leather", "canvas", "fabric",
        "straw", "chain_mesh", "patent", "other",
    ] = "other"
    bag_hardware_tone: Literal[
        "gold", "silver", "rose_gold", "mixed", "none"
    ] = "none"
    bag_exterior_pockets: Literal["yes", "no", "unclear"] = "unclear"
    bag_logo_visibility: Literal["prominent", "subtle", "none"] = "none"
    bag_lining_material: Literal[
        "fabric", "leather", "synthetic", "not_visible"
    ] = "not_visible"
    physical_confidence: float = 0.0
