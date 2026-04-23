from typing import Literal
from pydantic import BaseModel


class DressesPhysicalAttributes(BaseModel):
    dress_type: Literal[
        "midi_dress", "maxi_dress", "mini_dress", "wrap_dress", "shirt_dress",
        "bodycon_dress", "a_line_dress", "shift_dress", "other",
    ] = "other"
    dress_silhouette: Literal[
        "a_line", "bodycon", "wrap", "shift", "empire", "mermaid",
        "fit_and_flare", "column", "trapeze", "ballgown", "not_applicable",
    ] = "not_applicable"
    dress_neckline_style: Literal[
        "v_neck", "scoop", "crew", "boat", "halter", "turtle", "mock",
        "high_collar", "cowl", "square", "keyhole", "off_shoulder",
        "collared", "sweetheart", "not_applicable",
    ] = "not_applicable"
    dress_neckline_height: Literal["high", "medium", "low", "unclear"] = "unclear"
    dress_sleeve_style: Literal[
        "cap", "puff", "bishop", "bell", "dolman", "raglan", "flutter",
        "balloon", "straight", "tapered", "sleeveless", "not_applicable",
    ] = "not_applicable"
    dress_sleeve_length: Literal[
        "full", "three_quarter", "short", "sleeveless", "cap", "not_applicable"
    ] = "not_applicable"
    dress_length: Literal[
        "mini", "above_knee", "knee", "midi", "maxi", "floor", "not_applicable"
    ] = "not_applicable"
    dress_waistline: Literal[
        "high", "natural", "dropped", "empire", "none", "elastic", "belted", "not_applicable"
    ] = "not_applicable"
    dress_skirt_fullness: Literal[
        "fitted", "slight", "moderate", "full", "voluminous", "not_applicable"
    ] = "not_applicable"
    dress_back_style: Literal[
        "covered", "low_back", "open", "keyhole", "tie", "cut_out", "not_applicable"
    ] = "not_applicable"
    dress_closure: Literal[
        "zip", "button", "tie", "pullover", "wrap_tie", "not_applicable"
    ] = "not_applicable"
    dress_lining: Literal[
        "fully_lined", "partially_lined", "unlined", "unclear"
    ] = "unclear"
    physical_confidence: float = 0.0
