from typing import Literal
from pydantic import BaseModel


class ModestWearPhysicalAttributes(BaseModel):
    modest_type: Literal[
        "abaya_open", "abaya_closed", "butterfly_abaya", "kaftan",
        "jalabiya", "thobe", "prayer_dress", "other",
    ] = "other"
    abaya_opening_style: Literal[
        "open_front", "closed", "overhead", "wrap",
        "button_front", "zip_front", "not_applicable",
    ] = "not_applicable"
    abaya_fit: Literal[
        "straight", "a_line", "flared", "fitted_waist",
        "princess_cut", "not_applicable",
    ] = "not_applicable"
    abaya_sleeve_style: Literal[
        "straight", "bell", "butterfly", "wide", "fitted",
        "cuffed", "not_applicable",
    ] = "not_applicable"
    abaya_sleeve_length: Literal[
        "full", "three_quarter", "not_applicable"
    ] = "not_applicable"
    abaya_neckline: Literal[
        "round", "v_neck", "collar", "mock_turtle",
        "mandarin", "not_applicable",
    ] = "not_applicable"
    abaya_length: Literal[
        "floor", "ankle", "mid_calf", "not_applicable"
    ] = "not_applicable"
    abaya_lining: Literal[
        "fully_lined", "partially_lined", "unlined", "unclear"
    ] = "unclear"
    abaya_split_present: Literal["yes", "no", "unclear"] = "unclear"
    abaya_split_placement: Literal[
        "front", "back", "side", "not_applicable"
    ] = "not_applicable"
    abaya_embellishment_region: Literal[
        "cuffs", "hem", "chest", "yoke", "all_over", "none"
    ] = "none"
    abaya_cultural_origin: Literal[
        "gulf", "levantine", "north_african", "south_asian", "global", "unclear"
    ] = "unclear"
    abaya_under_compatibility: Literal[
        "fits_over_regular", "fitted_only", "slim_only", "unclear"
    ] = "unclear"
    physical_confidence: float = 0.0
