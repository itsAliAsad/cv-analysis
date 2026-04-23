"""
Modesty layer output schema.
Applied to all categories except: bag, footwear, accessory.
Type-aware: swimwear, activewear, and modest_wear each have calibrated evaluation.
"""

from typing import Literal, Optional
from pydantic import BaseModel, Field

_YNP = Literal["yes", "no", "partially", "not_applicable"]
_YMP  = Literal["yes", "mostly", "partially", "no", "not_applicable"]
_OPQ = Literal["opaque", "semi_transparent", "transparent", "not_applicable"]
_YRN = Literal["yes", "recommended", "no", "not_applicable"]
_YPN = Literal["yes", "partially", "no", "not_applicable"]
_YPO = Literal["yes", "possibly", "no"]
_HML = Literal["high", "medium", "low"]


class ModestyAttributes(BaseModel):
    # --- Overall ---
    modesty_generally_modest: _YMP = "not_applicable"
    modesty_assessment_confidence: _HML = "low"

    # --- Coverage ---
    modesty_chest_covered: _YNP = "not_applicable"
    modesty_arms_covered: _YNP = "not_applicable"
    modesty_back_covered: _YNP = "not_applicable"
    modesty_thighs_covered: _YNP = "not_applicable"
    modesty_ankles_covered: _YNP = "not_applicable"
    modesty_stays_covered_moving: Literal[
        "likely_yes", "uncertain", "likely_no", "not_applicable"
    ] = "not_applicable"

    # --- Transparency ---
    modesty_opacity: _OPQ = "not_applicable"
    modesty_inner_layer_required: _YRN = "not_applicable"
    modesty_opaque_during_movement: Literal[
        "yes", "uncertain", "no", "not_applicable"
    ] = "not_applicable"
    modesty_light_color_seethrough_risk: Literal[
        "yes", "no", "not_applicable"
    ] = "not_applicable"

    # --- Fit ---
    modesty_reveals_body_shape: Literal[
        "clearly", "moderately", "minimally", "not_at_all", "not_applicable"
    ] = "not_applicable"
    modesty_body_cling: Literal[
        "clings_to_body", "falls_naturally", "mixed", "not_applicable"
    ] = "not_applicable"

    # --- Purchase guidance ---
    modesty_suits_max_coverage: _YPN = "not_applicable"
    modesty_suits_loose_preference: _YPN = "not_applicable"
    modesty_safe_purchase: Literal[
        "yes", "with_caution", "no", "not_applicable"
    ] = "not_applicable"
    modesty_high_return_risk: Literal[
        "low", "moderate", "high", "not_applicable"
    ] = "not_applicable"

    # --- Context ---
    modesty_body_type_affects_outcome: _YPO = "possibly"
    modesty_criteria_met: str = ""       # pipe-delimited list
    modesty_criteria_failed: str = ""    # pipe-delimited list
    modesty_notes: str = ""

    modesty_confidence: float = Field(default=0.0, ge=0.0, le=1.0)
