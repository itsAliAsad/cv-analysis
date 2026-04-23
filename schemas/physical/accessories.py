from typing import Literal
from pydantic import BaseModel


class AccessoriesPhysicalAttributes(BaseModel):
    accessory_type: Literal[
        "jewelry", "belt", "scarf", "hijab", "hat",
        "sunglasses", "watch", "hair_accessory", "other",
    ] = "other"
    # jewelry
    jewelry_type: Literal[
        "necklace", "earring", "ring", "bracelet", "bangle",
        "anklet", "brooch", "set", "not_applicable",
    ] = "not_applicable"
    jewelry_metal_tone: Literal[
        "gold", "silver", "rose_gold", "bronze", "mixed", "not_applicable"
    ] = "not_applicable"
    jewelry_stone_present: Literal["yes", "no", "not_applicable"] = "not_applicable"
    jewelry_style: Literal[
        "minimal", "statement", "delicate", "chunky", "vintage", "not_applicable"
    ] = "not_applicable"
    # scarf / hijab
    scarf_style: Literal[
        "rectangle", "square", "triangle", "wrap", "not_applicable"
    ] = "not_applicable"
    hijab_style: Literal[
        "shayla", "al_amira", "khimar", "square", "wrap", "not_applicable"
    ] = "not_applicable"
    # hat
    hat_type: Literal[
        "cap", "beanie", "fedora", "bucket", "sun_hat",
        "beret", "not_applicable",
    ] = "not_applicable"
    # belt
    belt_width: Literal["thin", "medium", "wide", "not_applicable"] = "not_applicable"
    # sunglasses
    sunglasses_frame: Literal[
        "aviator", "wayfarer", "cat_eye", "round", "square", "not_applicable"
    ] = "not_applicable"
    sunglasses_lens_tint: Literal[
        "clear", "light", "medium", "dark", "mirrored", "not_applicable"
    ] = "not_applicable"
    physical_confidence: float = 0.0
