"""
Style layer output schema.
Occasions are structured: each of the 30 predefined occasions is a
separate float column (0.0 = not suitable, 1.0 = highly suitable).
"""

from typing import Literal, Optional
from pydantic import BaseModel, Field


class OccasionSuitability(BaseModel):
    occ_casual_daily: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_office_work: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_business_meeting: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_formal_dinner: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_wedding_guest: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_religious_gathering: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_friday_prayer: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_eid_celebration: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_iftar_dinner: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_nikah_ceremony: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_cultural_festival: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_family_gathering: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_gym_workout: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_beach_pool: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_travel: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_shopping: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_school_college: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_date_night: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_brunch: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_outdoor_event: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_graduation: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_evening_gala: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_cocktail_party: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_home_lounging: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_sports_event: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_resort_vacation: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_casual_dining: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_park_picnic: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_work_from_home: float = Field(default=0.0, ge=0.0, le=1.0)
    occ_ceremony_formal: float = Field(default=0.0, ge=0.0, le=1.0)


class StyleAttributes(BaseModel):
    # --- Aesthetic ---
    style_aesthetic_tags: str = ""   # pipe-delimited: quiet_luxury|minimalist|...
    style_trend_alignment: Literal[
        "timeless", "classic", "trendy", "micro_trend", "unclear"
    ] = "unclear"
    style_target_demographic: Literal[
        "teen", "young_adult", "mature", "all_ages", "unclear"
    ] = "unclear"
    style_gender_target: Literal["womens", "mens", "unisex", "unclear"] = "unclear"

    # --- Professional ---
    style_professional_suitable: Literal[
        "true", "false", "not_applicable"
    ] = "not_applicable"
    style_professional_analysis: str = ""

    # --- Cultural ---
    style_cultural_category: Literal[
        "western_casual", "western_formal", "islamic_modest",
        "south_asian_traditional", "east_asian_traditional",
        "african_traditional", "multi_cultural", "other", "unclear",
    ] = "unclear"

    # --- Color ---
    color_family: Literal[
        "neutral", "warm", "cool", "pastel", "jewel_tone",
        "earth_tone", "metallic", "fluorescent", "mixed", "unclear",
    ] = "unclear"
    color_palette: Literal[
        "monochrome", "two_tone", "multi_color", "gradient",
        "colorblock", "unclear",
    ] = "unclear"
    color_dominant_1: str = ""
    color_dominant_2: str = ""
    color_dominant_3: str = ""
    color_finish: Literal[
        "matte", "glossy", "metallic", "iridescent", "pearlescent",
        "heathered", "unclear",
    ] = "unclear"
    color_seasonal: Literal["spring", "summer", "autumn", "winter", "unclear"] = "unclear"

    # --- Pattern ---
    pattern_family: Literal[
        "solid", "animal", "geometric", "floral", "abstract",
        "ethnic", "graphic", "stripe", "plaid", "unclear",
    ] = "unclear"
    pattern_name: str = "none"
    pattern_scale: Literal[
        "micro", "small", "medium", "large", "oversized", "not_applicable"
    ] = "not_applicable"
    pattern_placement: Literal[
        "allover", "placement", "border", "panel", "not_applicable"
    ] = "not_applicable"

    # --- Fabric (universal, not subcategory-specific physical) ---
    fabric_name: str = "other"
    fabric_weight: Literal["lightweight", "medium", "heavy", "unclear"] = "unclear"
    fabric_stretch: Literal["yes", "no", "slightly", "unclear"] = "unclear"
    fabric_texture: str = "unclear"

    # --- Embellishment ---
    embellishment_present: Literal["yes", "no", "unclear"] = "unclear"
    embellishment_types: str = ""         # pipe-delimited
    embroidery_technique: str = "none"

    # --- Description ---
    one_line_description: str = ""
    occasion_notes: str = ""

    style_confidence: float = Field(default=0.0, ge=0.0, le=1.0)

    # --- Structured occasions (flat columns) ---
    occasions: OccasionSuitability = OccasionSuitability()
