"""
Classifier layer output schema.
The highlighted_item_description is the key artifact — it gets injected
into every downstream prompt so all layers focus on the right garment.
"""

from typing import Literal, Optional
from pydantic import BaseModel, Field


Category = Literal[
    "top", "bottom", "dress", "modest_wear", "ethnic_wear",
    "co_ord_set", "outerwear", "activewear", "swimwear",
    "loungewear", "footwear", "bag", "accessory",
]

Subcategory = Literal[
    # tops
    "tshirt", "shirt", "blouse", "polo", "hoodie", "sweatshirt",
    "tank", "crop_top", "bodysuit", "tunic", "vest_top",
    # bottoms
    "trousers", "jeans", "shorts", "skirt", "leggings",
    "palazzo", "culottes", "joggers",
    # dresses
    "midi_dress", "maxi_dress", "mini_dress", "wrap_dress",
    "shirt_dress", "bodycon_dress", "a_line_dress", "shift_dress",
    # modest wear
    "abaya_open", "abaya_closed", "butterfly_abaya", "kaftan",
    "jalabiya", "thobe", "prayer_dress",
    # ethnic wear
    "salwar_kameez", "kurta", "kurti", "anarkali", "lehenga",
    "saree", "ao_dai", "cheongsam", "hanbok", "kebaya",
    # co-ord sets
    "two_piece_set", "three_piece_set",
    # outerwear
    "blazer", "jacket", "coat", "cardigan", "puffer",
    "trench_coat", "vest_outerwear", "cape",
    # activewear
    "sports_top", "sports_bottom", "tracksuit", "sports_dress", "rash_guard",
    # swimwear
    "bikini", "one_piece_swimsuit", "tankini", "burkini", "swim_shorts",
    # loungewear
    "pajama_set", "house_dress", "robe", "lounge_set",
    # footwear
    "heels", "flats", "sneakers", "boots", "sandals",
    "loafers", "mules", "oxfords",
    # bags
    "tote", "crossbody", "clutch", "backpack", "shoulder_bag",
    "bucket_bag", "satchel", "mini_bag",
    # accessories
    "jewelry", "belt", "scarf", "hijab", "hat",
    "sunglasses", "watch", "hair_accessory",
    # fallback
    "other",
]


class ClassifierResult(BaseModel):
    category: Category
    subcategory: Subcategory
    highlighted_item_description: str
    classifier_confidence: float = Field(ge=0.0, le=1.0)
    classifier_notes: str = ""
