from typing import Literal
from pydantic import BaseModel


class FootwearPhysicalAttributes(BaseModel):
    footwear_type: Literal[
        "heels", "flats", "sneakers", "boots", "sandals",
        "loafers", "mules", "oxfords", "slippers", "other",
    ] = "other"
    footwear_heel_type: Literal[
        "stiletto", "block", "wedge", "kitten", "cone",
        "platform", "flat", "not_applicable",
    ] = "not_applicable"
    footwear_heel_height: Literal[
        "flat", "low_under3cm", "mid_3to6cm", "high_6to9cm",
        "ultra_over9cm", "not_applicable",
    ] = "not_applicable"
    footwear_toe_shape: Literal[
        "round", "pointed", "almond", "square",
        "open", "peep_toe", "not_applicable",
    ] = "not_applicable"
    footwear_ankle_coverage: Literal[
        "none", "strap_only", "ankle_boot", "mid_calf",
        "knee", "thigh", "not_applicable",
    ] = "not_applicable"
    footwear_closure: Literal[
        "slip_on", "lace", "buckle", "zip", "velcro",
        "elastic", "chelsea", "not_applicable",
    ] = "not_applicable"
    footwear_material: Literal[
        "leather", "suede", "canvas", "synthetic", "fabric",
        "patent", "mesh", "other",
    ] = "other"
    footwear_sole_type: Literal[
        "rubber", "leather", "synthetic", "platform", "crepe", "unclear"
    ] = "unclear"
    footwear_occasion: Literal[
        "casual", "formal", "athletic", "evening", "outdoor", "unclear"
    ] = "unclear"
    physical_confidence: float = 0.0
