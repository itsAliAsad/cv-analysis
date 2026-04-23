# MDST Pipeline — Modesty Decision Support Tool

A multi-layer VLM pipeline that receives a CSV of fashion products (with product ID, image path, title, and scraped description), analyzes each product image through sequential AI layers, and outputs a structured per-subcategory CSV catalog with physical, modesty, and style attributes. All subcategory CSVs are merged at the end into one master catalog.

---

## Architecture Overview

```
Input CSV (product_id, image_path, title, description, product_url)
              │
              ▼
 ┌────────────────────────────────────────────────┐
 │   Layer 0: Classifier                          │
 │                                                │
 │   Inputs:  image + title + scraped description │
 │   Outputs: category, subcategory,              │
 │            highlighted_item_description        │
 │                                                │
 │   The highlighted_item_description is a        │
 │   plain-English string that identifies the     │
 │   specific product in the image and is passed  │
 │   to all downstream layers verbatim, so they   │
 │   all analyze the same item and not the        │
 │   model's full outfit.                         │
 │                                                │
 │   Example: "the navy linen palazzo trousers,   │
 │   not the white blouse the model is wearing"   │
 └────────────────────────────────────────────────┘
              │
              ▼ (routes based on subcategory)
 ┌────────────────────────────────────────────────┐
 │   Layer 1: Physical Attributes                 │
 │                                                │
 │   Subcategory-specific prompt fires.           │
 │   Tops → neckline, sleeve, fit, length, etc.  │
 │   Bags → strap, closure, material, size, etc. │
 │   Co-ord sets → both top + bottom in one call │
 │   (one row per product, never split)           │
 └────────────────────────────────────────────────┘
              │
              ▼
 ┌────────────────────────────────────────────────┐
 │   Layer 2: Modesty Extraction                  │
 │                                                │
 │   Universal assessment, type-aware.            │
 │   Swimwear is evaluated as swimwear.           │
 │   Activewear is evaluated in athletic context. │
 │   Modest wear gets deep coverage evaluation.   │
 │   Skipped entirely for bags, footwear,         │
 │   accessories (all fields → null).             │
 └────────────────────────────────────────────────┘
              │
              ▼
 ┌────────────────────────────────────────────────┐
 │   Layer 3: Style & Aesthetic                   │
 │                                                │
 │   Color, pattern, fabric, embellishments,      │
 │   aesthetic tags, trend alignment, cultural    │
 │   category, professional suitability.          │
 │                                                │
 │   Occasions are STRUCTURED: 30 predefined      │
 │   float columns (0.0–1.0 confidence each),     │
 │   not a JSON blob. Fully filterable in SQL     │
 │   and pandas without parsing.                  │
 └────────────────────────────────────────────────┘
              │
              ▼
 ┌────────────────────────────────────────────────┐
 │   Atomic Write                                 │
 │                                                │
 │   Row is written to subcategory CSV only       │
 │   after all four layers succeed.               │
 │   A failed layer is retried up to max_retries  │
 │   times. If it still fails, the product is     │
 │   skipped and logged — no partial rows.        │
 └────────────────────────────────────────────────┘
              │
              ▼
 ┌────────────────────────────────────────────────┐
 │   Aggregator (run separately after batch)      │
 │                                                │
 │   pandas concat of all subcategory CSVs.       │
 │   Irrelevant columns are NaN for each row.     │
 │   Output: master_catalog.csv                   │
 └────────────────────────────────────────────────┘
```

**Layers run sequentially and are atomic.** Each layer is retried independently on failure (exponential backoff). A product row is written only when all four layers succeed. An interrupted run resumes from the last completed layer via the checkpoint file — no product is reprocessed from scratch unless `--force` is passed.

---

## Directory Structure

```
mdst_pipeline/
├── pipeline.py                      # Entry point — all CLI commands
├── config.py                        # Pydantic settings (AWS, model IDs, retry)
├── Makefile                         # Convenience targets
│
├── classifier/
│   └── classifier.py                # Layer 0: category + subcategory detection
│
├── layers/
│   ├── modesty/
│   │   └── modesty_layer.py         # Layer 2: universal modesty extraction
│   ├── style/
│   │   └── style_layer.py           # Layer 3: style, occasions, color, pattern
│   └── physical/                    # Layer 1: one module per subcategory group
│       ├── tops.py                  # tshirt, shirt, blouse, polo, hoodie, ...
│       ├── bottoms.py               # trousers, jeans, shorts, skirt, leggings, ...
│       ├── dresses.py               # midi, maxi, mini, wrap, shirt_dress, ...
│       ├── modest_wear.py           # abaya (open/closed/butterfly), kaftan, ...
│       ├── ethnic_wear.py           # salwar_kameez, kurta, lehenga, saree, ...
│       ├── co_ord_sets.py           # two_piece_set, three_piece_set
│       ├── outerwear.py             # blazer, jacket, coat, cardigan, puffer, ...
│       ├── activewear.py            # sports_top, sports_bottom, tracksuit, ...
│       ├── swimwear.py              # bikini, one_piece, burkini, tankini, ...
│       ├── loungewear.py            # pajama_set, robe, house_dress, lounge_set
│       ├── footwear.py              # heels, flats, sneakers, boots, sandals, ...
│       ├── bags.py                  # tote, crossbody, clutch, backpack, ...
│       └── accessories.py           # jewelry, hijab, scarf, belt, hat, ...
│
├── schemas/
│   ├── universal.py                 # Columns in every row (scrape metadata + pipeline)
│   ├── classifier.py                # ClassifierResult schema
│   ├── modesty.py                   # ModestyAttributes schema
│   ├── style.py                     # StyleAttributes + OccasionSuitability schema
│   └── physical/                    # One Pydantic model per subcategory group
│       ├── tops.py
│       ├── bottoms.py
│       ├── dresses.py
│       ├── modest_wear.py
│       ├── ethnic_wear.py
│       ├── co_ord_sets.py
│       ├── outerwear.py
│       ├── activewear.py
│       ├── swimwear.py
│       ├── loungewear.py
│       ├── footwear.py
│       ├── bags.py
│       └── accessories.py
│
├── prompts/
│   ├── classifier_prompt.py         # Classifier prompt template
│   ├── modesty_prompt.py            # Modesty layer prompt template
│   ├── style_prompt.py              # Style layer prompt template
│   └── physical/                    # One prompt file per subcategory group
│       ├── tops_prompt.py
│       ├── bottoms_prompt.py
│       ├── dresses_prompt.py
│       ├── modest_wear_prompt.py
│       ├── ethnic_wear_prompt.py
│       ├── co_ord_sets_prompt.py
│       ├── outerwear_prompt.py
│       ├── activewear_prompt.py
│       ├── swimwear_prompt.py
│       ├── loungewear_prompt.py
│       ├── footwear_prompt.py
│       ├── bags_prompt.py
│       └── accessories_prompt.py
│
├── output/
│   ├── csv_writer.py                # Writes one product row to its subcategory CSV
│   └── aggregator.py                # Merges all subcategory CSVs → master_catalog.csv
│
└── utils/
    ├── bedrock_client.py            # AWS Bedrock Converse API wrapper
    ├── image_utils.py               # In-memory resize, format detection
    ├── parsing.py                   # Flat key:value response parser
    └── retry.py                     # Exponential backoff decorator + Checkpoint class
```

---

## Input CSV Format

The pipeline accepts a CSV file with the following columns:

| Column | Required | Description |
|---|---|---|
| `product_id` | **Yes** | Unique identifier. Used for checkpointing and as the primary key in the output. Must be unique across the entire catalog. |
| `image_path` | **Yes** | Absolute path (or path relative to where you run the pipeline) to the product image. Supports `.jpg`, `.jpeg`, `.png`, `.webp`, `.gif`. |
| `title` | **Yes** | Product title as it appears on the listing. Sent to the classifier to resolve ambiguity (e.g. "Navy Linen Palazzo Trousers" tells the classifier to focus on the trousers even if the model is also wearing a top). |
| `description` | No | Scraped product description. Helps the classifier identify fabric, purpose, and subcategory from text when the image is ambiguous. |
| `product_url` | No | Source URL. Stored as metadata in the output, not used for analysis. |

### Example `products.csv`

```csv
product_id,image_path,title,description,product_url
P001,/data/images/P001.jpg,Navy Linen Palazzo Trousers,"Wide-leg high-waist palazzo in breathable linen. Available in navy and white.",https://shop.example.com/P001
P002,/data/images/P002.jpg,Open-Front Butterfly Abaya,"Flowy chiffon abaya with wide butterfly sleeves and embroidered cuffs.",https://shop.example.com/P002
P003,/data/images/P003.jpg,Burkini Set,"Full-coverage modest swimwear with attached cap, UPF 50+.",https://shop.example.com/P003
P004,/data/images/P004.jpg,Tan Leather Crossbody Bag,"Structured vegan leather crossbody with gold chain strap.",https://shop.example.com/P004
```

---

## Setup

### Requirements
```
python >= 3.11
```

### Install dependencies
```bash
pip install -r requirements.txt
```

Or with make:
```bash
make install
```

### AWS Credentials

The pipeline calls AWS Bedrock. You need credentials with `bedrock:InvokeModel` permission on the configured model IDs.

**Option 1 — AWS CLI (recommended for local dev):**
```bash
aws configure
```

**Option 2 — Environment variables:**
```bash
export AWS_ACCESS_KEY_ID=AKIA...
export AWS_SECRET_ACCESS_KEY=...
export AWS_DEFAULT_REGION=us-east-1
```

**Option 3 — IAM role (recommended for production).** Attach a Bedrock policy to the EC2/ECS/Lambda role running the pipeline.

---

## Commands

All commands go through `pipeline.py`. There is also a `Makefile` with shortcuts.

---

### `batch` — Process a CSV of products

```bash
python pipeline.py batch --csv products.csv

# with options
python pipeline.py batch \
  --csv products.csv \
  --output-dir ./output \
  --force
```

| Flag | Default | Description |
|---|---|---|
| `--csv` | *(required)* | Path to the input CSV file |
| `--output-dir` | `./output` | Where to write per-subcategory CSVs |
| `--force` | false | Reprocess products already marked complete in the checkpoint |
| `--region` | `us-east-1` | AWS region override |

**Makefile:**
```bash
make batch CSV=products.csv
make batch-force CSV=products.csv        # ignore checkpoint
make batch CSV=products.csv OUT_DIR=/data/output
```

The batch command resumes automatically from the last completed layer if interrupted. Re-running without `--force` skips already-complete products.

---

### `single` — Process one product image

Useful for testing a single product before running a full batch, or for ad-hoc analysis.

```bash
python pipeline.py single \
  --image /path/to/product.jpg \
  --title "Black Open-Front Abaya" \
  --description "Flowy chiffon abaya with lace cuffs and a loose silhouette." \
  --product-id P001 \
  --url https://shop.example.com/P001
```

| Flag | Default | Description |
|---|---|---|
| `--image` | *(required)* | Path to the product image |
| `--title` | `""` | Product title |
| `--description` | `""` | Scraped product description |
| `--product-id` | `single_product` | ID to use in the checkpoint and output CSV |
| `--url` | `""` | Product URL (metadata only) |
| `--output-dir` | `./output` | Output directory |

**Makefile:**
```bash
make single IMAGE=/data/img.jpg TITLE="Black Abaya" DESC="Flowy chiffon..." ID=P001
```

---

### `merge` — Merge subcategory CSVs into master catalog

Run this after a batch completes to produce the unified `master_catalog.csv`.

```bash
python pipeline.py merge

# with options
python pipeline.py merge \
  --input-dir ./output \
  --output ./output/master_catalog.csv
```

| Flag | Default | Description |
|---|---|---|
| `--input-dir` | `./output` | Directory containing per-subcategory CSVs |
| `--output` | `./output/master_catalog.csv` | Output path for the merged file |

**Makefile:**
```bash
make merge
make merge OUT_DIR=./output MASTER=./master_catalog.csv
```

The merged file has every column from every subcategory. Rows from other subcategories have `NaN` for columns that don't apply to them.

---

### `status` — Show checkpoint progress

Shows how many products have completed each layer, and lists which products are stuck and on which layer.

```bash
python pipeline.py status
```

Example output:
```
Checkpoint: ./output/.checkpoint.json
  Complete:   142
  Incomplete: 8
  Total:      150

Incomplete products (pending layers):
  P047
    done:    classifier, physical, modesty
    pending: style
  P091
    done:    classifier
    pending: physical, modesty, style
```

**Makefile:**
```bash
make status
```

---

### `retry` — Retry incomplete products

Re-runs only the products that did not fully complete in a previous batch. Reads from the checkpoint to find incomplete products, then matches them against the same CSV to get their image paths.

```bash
python pipeline.py retry --csv products.csv
```

| Flag | Default | Description |
|---|---|---|
| `--csv` | *(required)* | Same CSV used for the original batch |
| `--output-dir` | `./output` | Output directory |

**Makefile:**
```bash
make retry CSV=products.csv
```

---

### Full run shortcut

```bash
make run CSV=products.csv
```

Equivalent to `make batch` followed by `make merge`.

---

### `clean` — Delete output files

```bash
make clean
```

Removes all `output/*.csv` and the checkpoint file. Does **not** delete source images.

---

## Output: CSV Schema

### Per-subcategory CSVs (written during batch)

One CSV per subcategory, e.g. `abaya_open.csv`, `palazzo.csv`, `tote.csv`. Each contains the universal columns plus the subcategory-specific physical columns for that product type.

### master_catalog.csv (written by merge)

Every column from every subcategory in one wide table. Each row has `NaN` for columns that belong to other subcategories.

### Universal columns (every row)

| Column | Source | Description |
|---|---|---|
| `product_id` | Input CSV | Unique product identifier |
| `product_title` | Input CSV | Product title |
| `product_url` | Input CSV | Source URL |
| `scraped_description` | Input CSV | Scraped description |
| `image_path` | Input CSV | Path to the product image |
| `category` | Classifier | Top-level category (top, bottom, dress, ...) |
| `subcategory` | Classifier | Detailed subcategory (palazzo, abaya_open, ...) |
| `highlighted_item_description` | Classifier | Plain-English focus string passed to all downstream layers |
| `classifier_confidence` | Classifier | Float 0–1 |
| `analysis_timestamp` | Pipeline | ISO 8601 UTC timestamp |
| `model_used_classifier` | Pipeline | Bedrock model ID used for classifier |
| `model_used_physical` | Pipeline | Bedrock model ID used for physical layer |
| `model_used_modesty` | Pipeline | Bedrock model ID used for modesty layer |
| `model_used_style` | Pipeline | Bedrock model ID used for style layer |
| `overall_confidence` | Pipeline | Mean of all four layer confidence scores |
| `processing_errors` | Pipeline | Pipe-delimited list of any non-fatal errors |

### Modesty columns (null for bags, footwear, accessories)

| Column | Values |
|---|---|
| `modesty_generally_modest` | yes / mostly / partially / no / not_applicable |
| `modesty_assessment_confidence` | high / medium / low |
| `modesty_chest_covered` | yes / no / partially / not_applicable |
| `modesty_arms_covered` | yes / no / partially / not_applicable |
| `modesty_back_covered` | yes / no / partially / not_applicable |
| `modesty_thighs_covered` | yes / no / partially / not_applicable |
| `modesty_ankles_covered` | yes / no / partially / not_applicable |
| `modesty_stays_covered_moving` | likely_yes / uncertain / likely_no / not_applicable |
| `modesty_opacity` | opaque / semi_transparent / transparent / not_applicable |
| `modesty_inner_layer_required` | yes / recommended / no / not_applicable |
| `modesty_reveals_body_shape` | clearly / moderately / minimally / not_at_all / not_applicable |
| `modesty_body_cling` | clings_to_body / falls_naturally / mixed / not_applicable |
| `modesty_suits_max_coverage` | yes / partially / no / not_applicable |
| `modesty_suits_loose_preference` | yes / partially / no / not_applicable |
| `modesty_safe_purchase` | yes / with_caution / no / not_applicable |
| `modesty_high_return_risk` | low / moderate / high / not_applicable |
| `modesty_body_type_affects_outcome` | yes / possibly / no |
| `modesty_criteria_met` | Pipe-delimited list |
| `modesty_criteria_failed` | Pipe-delimited list |
| `modesty_confidence` | Float 0–1 |

### Style columns (near-universal)

| Column | Values |
|---|---|
| `style_aesthetic_tags` | Pipe-delimited: quiet_luxury\|minimalist\|cottagecore\|... |
| `style_trend_alignment` | timeless / classic / trendy / micro_trend |
| `style_target_demographic` | teen / young_adult / mature / all_ages |
| `style_gender_target` | womens / mens / unisex |
| `style_professional_suitable` | true / false / not_applicable |
| `style_professional_analysis` | Text (max 15 words) |
| `style_cultural_category` | western_casual / western_formal / islamic_modest / south_asian_traditional / ... |
| `color_family` | neutral / warm / cool / pastel / jewel_tone / earth_tone / metallic / ... |
| `color_palette` | monochrome / two_tone / multi_color / gradient / colorblock |
| `color_dominant_1` | Specific color name (e.g. navy, blush, charcoal) |
| `color_dominant_2` | Second dominant color |
| `color_dominant_3` | Third dominant color |
| `color_finish` | matte / glossy / metallic / iridescent / pearlescent / heathered |
| `color_seasonal` | spring / summer / autumn / winter |
| `pattern_family` | solid / animal / geometric / floral / abstract / ethnic / graphic / stripe / plaid |
| `pattern_name` | Specific (houndstooth, ikat, ditsy_floral, leopard, ...) |
| `pattern_scale` | micro / small / medium / large / oversized / not_applicable |
| `pattern_placement` | allover / placement / border / panel / not_applicable |
| `fabric_name` | chiffon / cotton / denim / jersey / velvet / linen / silk / ... |
| `fabric_weight` | lightweight / medium / heavy |
| `fabric_stretch` | yes / no / slightly |
| `fabric_texture` | smooth / ribbed / boucle / fuzzy / crinkled / ... |
| `embellishment_present` | yes / no |
| `embellishment_types` | Pipe-delimited: embroidery\|sequins\|lace_trim\|beading\|... |
| `embroidery_technique` | chikankari / zardozi / phulkari / kantha / mirror_work / none / ... |
| `one_line_description` | 15–25 word factual summary |
| `style_confidence` | Float 0–1 |

### Occasion columns (structured floats, 0.0–1.0)

Each is a separate column — no JSON parsing required.

| Column | Occasion |
|---|---|
| `occ_casual_daily` | Everyday casual wear |
| `occ_office_work` | Office environment |
| `occ_business_meeting` | Client / formal business |
| `occ_formal_dinner` | Restaurant, formal evening |
| `occ_wedding_guest` | Wedding attendance |
| `occ_religious_gathering` | General religious event |
| `occ_friday_prayer` | Jumu'ah / mosque |
| `occ_eid_celebration` | Eid al-Fitr / al-Adha |
| `occ_iftar_dinner` | Ramadan iftar gathering |
| `occ_nikah_ceremony` | Islamic wedding ceremony |
| `occ_cultural_festival` | Cultural / heritage event |
| `occ_family_gathering` | Home / family setting |
| `occ_gym_workout` | Gym / fitness |
| `occ_beach_pool` | Beach or poolside |
| `occ_travel` | Transit / airport / travel |
| `occ_shopping` | Casual shopping |
| `occ_school_college` | Academic setting |
| `occ_date_night` | Romantic / social evening |
| `occ_brunch` | Casual daytime social |
| `occ_outdoor_event` | Park / picnic / outdoor gathering |
| `occ_graduation` | Graduation ceremony |
| `occ_evening_gala` | Black tie / gala |
| `occ_cocktail_party` | Semi-formal social |
| `occ_home_lounging` | At-home comfort |
| `occ_sports_event` | Watching / attending sports |
| `occ_resort_vacation` | Resort / holiday |
| `occ_casual_dining` | Casual restaurant |
| `occ_park_picnic` | Outdoor leisure |
| `occ_work_from_home` | WFH / home office |
| `occ_ceremony_formal` | Formal ceremony (non-religious) |

---

## Configuration

All settings live in `config.py` as a Pydantic model. Every field can be overridden with an environment variable prefixed `MDST_`.

| Field | Default | Env var | Description |
|---|---|---|---|
| `aws_region` | `us-east-1` | `MDST_AWS_REGION` | AWS region for Bedrock |
| `classifier_model_id` | claude-haiku-4-5 | `MDST_CLASSIFIER_MODEL_ID` | Classifier model |
| `physical_model_id` | claude-haiku-4-5 | `MDST_PHYSICAL_MODEL_ID` | Physical layer model |
| `modesty_model_id` | claude-haiku-4-5 | `MDST_MODESTY_MODEL_ID` | Modesty layer model |
| `style_model_id` | claude-haiku-4-5 | `MDST_STYLE_MODEL_ID` | Style layer model |
| `max_tokens` | `2048` | `MDST_MAX_TOKENS` | Max output tokens per call |
| `temperature` | `0.0` | `MDST_TEMPERATURE` | Sampling temperature |
| `max_image_size` | `1024` | `MDST_MAX_IMAGE_SIZE` | Longest image side (px) before resize |
| `max_retries` | `3` | `MDST_MAX_RETRIES` | Retries per layer before giving up |
| `retry_backoff_base` | `2` | `MDST_RETRY_BACKOFF_BASE` | Exponential backoff base (seconds) |
| `output_dir` | `./output` | `MDST_OUTPUT_DIR` | Per-subcategory CSV directory |
| `checkpoint_file` | `./output/.checkpoint.json` | `MDST_CHECKPOINT_FILE` | Resume file path |

### Upgrading a specific layer to a stronger model

If modest_wear products need higher accuracy on the physical layer, you can run only that subcategory with Sonnet:

```bash
MDST_PHYSICAL_MODEL_ID=us.anthropic.claude-sonnet-4-6 \
  python pipeline.py batch --csv modest_wear_products.csv --force
```

---

## Retry & Checkpoint Behavior

- Each layer call is wrapped with `@with_retry(max_retries=3)` and exponential backoff (`2^attempt` seconds: 1s, 2s, 4s).
- The checkpoint file (`output/.checkpoint.json`) records which layers have succeeded per product ID.
- A row is written to the CSV **only after all four layers succeed** — no partial rows.
- If a layer exhausts all retries, the product is logged as failed and the pipeline moves to the next product.
- Re-running `batch` picks up from where it left off. Use `--force` to reprocess already-complete products.
- `retry` re-runs only the products still marked incomplete in the checkpoint.

### Checkpoint file format

```json
{
  "P001": { "classifier": true, "physical": true, "modesty": true, "style": true },
  "P002": { "classifier": true, "physical": true, "modesty": false },
  "P003": { "classifier": true }
}
```

---

## How to Add a New Subcategory

1. Add the subcategory string to the `Subcategory` Literal in `schemas/classifier.py`
2. Create `schemas/physical/<subcategory>.py` — define a Pydantic `BaseModel` with all physical fields
3. Create `prompts/physical/<subcategory>_prompt.py` — write `build_<subcategory>_prompt()`. Every field in the prompt must map 1-to-1 to a field in the schema
4. Create `layers/physical/<subcategory>.py` — implement `run()`. Use `layers/physical/tops.py` as the reference implementation
5. Register the subcategory → module mapping in `_PHYSICAL_LAYER_MAP` in `pipeline.py`
6. The aggregator picks up the new subcategory CSV automatically at merge time

---

## How to Add a New Layer

1. Create `layers/<name>/<name>_layer.py` with a `run()` function
2. Define the output schema in `schemas/<name>.py`
3. Write the prompt template in `prompts/<name>_prompt.py`
4. Add `run()` call in the correct position in `_process_one()` in `pipeline.py`
5. Add the new layer name to `Checkpoint.LAYERS` in `utils/retry.py`
6. Add `model_used_<name>` to `UniversalFields` in `schemas/universal.py`

---

## How to Edit a Prompt

Prompts are in `prompts/`. They are plain Python functions that return a string — no special syntax.

To update a prompt:
1. Edit the relevant file in `prompts/physical/` (or `prompts/modesty_prompt.py`, `prompts/style_prompt.py`)
2. **Every field key in the prompt must exactly match the key that the layer's `parse_flat_response` call maps to the Pydantic schema.** If you add a new prompt field, add the corresponding field to the schema and the parsing block in the layer.
3. Run `make single IMAGE=... TITLE=...` to test the updated prompt on one product before running a full batch.

---

## Troubleshooting

**`NotImplementedError` on a subcategory**  
The physical layer or prompt for that subcategory is not implemented. Check `layers/physical/<subcategory>.py`.

**Bedrock `AccessDeniedException`**  
Your IAM credentials do not have `bedrock:InvokeModel` on the model ARN. Check your AWS policy.

**Image not found**  
`image_path` in the CSV must be an absolute path, or relative to the directory where you run `pipeline.py`. Check that the file exists before running a batch.

**Products stuck on the same layer repeatedly**  
Increase `MDST_MAX_RETRIES` or check the model response format. Enable verbose output by checking `[bedrock]` log lines for token counts and response snippets.

**`validation error` from Pydantic**  
The VLM returned a value not in the Literal type's allowed set. Check the prompt for that layer — the allowed values in the prompt must match the Literal values in the schema exactly.

**Output CSV has wrong columns after adding a new subcategory**  
Re-run `make merge` — the aggregator rebuilds `master_catalog.csv` from scratch every time.
