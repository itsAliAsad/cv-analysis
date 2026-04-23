from typing import Literal
from pydantic import BaseModel


class EthnicWearPhysicalAttributes(BaseModel):
    ethnic_type: Literal[
        "salwar_kameez", "kurta", "kurti", "anarkali", "lehenga",
        "saree", "ao_dai", "cheongsam", "hanbok", "kebaya", "other",
    ] = "other"
    ethnic_set_components: Literal[
        "kameez_only", "kameez_salwar", "kameez_salwar_dupatta",
        "lehenga_choli", "lehenga_choli_dupatta",
        "saree_blouse", "kurta_only", "other", "not_applicable",
    ] = "not_applicable"
    ethnic_kameez_length: Literal[
        "hip", "tunic", "knee", "midi", "floor", "not_applicable"
    ] = "not_applicable"
    ethnic_kameez_silhouette: Literal[
        "straight", "a_line", "anarkali", "asymmetric", "not_applicable"
    ] = "not_applicable"
    ethnic_salwar_type: Literal[
        "straight", "patiala", "dhoti", "palazzo", "churidar",
        "sharara", "not_applicable",
    ] = "not_applicable"
    ethnic_dupatta_style: Literal[
        "long_rectangle", "triangular", "circular", "not_applicable"
    ] = "not_applicable"
    ethnic_embroidery_technique: Literal[
        "chikankari", "zardozi", "phulkari", "kantha", "mirror_work",
        "thread_work", "gota_patti", "none",
    ] = "none"
    ethnic_occasion_formality: Literal[
        "casual", "semi_formal", "formal", "bridal", "festive", "unclear"
    ] = "unclear"
    ethnic_region: Literal[
        "punjabi", "lucknowi", "rajasthani", "gujarati", "bengali",
        "hyderabadi", "south_indian", "global", "unclear",
    ] = "unclear"
    physical_confidence: float = 0.0
