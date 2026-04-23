"""
MDST Pipeline — entry point and orchestrator.

Commands:
    batch   Process a CSV file of products end-to-end
    single  Process one product image
    merge   Merge all subcategory CSVs into master_catalog.csv
    status  Show per-product layer completion from the checkpoint file
    retry   Re-run only products that did not fully complete
"""

import argparse
import csv
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from config import MDSTConfig
from utils.bedrock_client import BedrockClient
from utils.retry import Checkpoint
from output.csv_writer import write_row, write_other_row
from schemas.universal import UniversalFields

import classifier.classifier as classifier_layer
import layers.modesty.modesty_layer as modesty_layer
import layers.style.style_layer as style_layer

from layers.physical import (
    tops, bottoms, dresses, modest_wear, ethnic_wear, co_ord_sets,
    outerwear, activewear, swimwear, loungewear, footwear, bags, accessories,
)

_PHYSICAL_LAYER_MAP: dict = {
    "tshirt": tops, "shirt": tops, "blouse": tops, "polo": tops,
    "hoodie": tops, "sweatshirt": tops, "tank": tops, "crop_top": tops,
    "bodysuit": tops, "tunic": tops, "vest_top": tops,
    "trousers": bottoms, "jeans": bottoms, "shorts": bottoms, "skirt": bottoms,
    "leggings": bottoms, "palazzo": bottoms, "culottes": bottoms, "joggers": bottoms,
    "midi_dress": dresses, "maxi_dress": dresses, "mini_dress": dresses,
    "wrap_dress": dresses, "shirt_dress": dresses, "bodycon_dress": dresses,
    "a_line_dress": dresses, "shift_dress": dresses,
    "abaya_open": modest_wear, "abaya_closed": modest_wear,
    "butterfly_abaya": modest_wear, "kaftan": modest_wear,
    "jalabiya": modest_wear, "thobe": modest_wear, "prayer_dress": modest_wear,
    "salwar_kameez": ethnic_wear, "kurta": ethnic_wear, "kurti": ethnic_wear,
    "anarkali": ethnic_wear, "lehenga": ethnic_wear, "saree": ethnic_wear,
    "ao_dai": ethnic_wear, "cheongsam": ethnic_wear, "hanbok": ethnic_wear,
    "kebaya": ethnic_wear,
    "two_piece_set": co_ord_sets, "three_piece_set": co_ord_sets,
    "blazer": outerwear, "jacket": outerwear, "coat": outerwear,
    "cardigan": outerwear, "puffer": outerwear, "trench_coat": outerwear,
    "vest_outerwear": outerwear, "cape": outerwear,
    "sports_top": activewear, "sports_bottom": activewear, "tracksuit": activewear,
    "sports_dress": activewear, "rash_guard": activewear,
    "bikini": swimwear, "one_piece_swimsuit": swimwear, "tankini": swimwear,
    "burkini": swimwear, "swim_shorts": swimwear,
    "pajama_set": loungewear, "house_dress": loungewear,
    "robe": loungewear, "lounge_set": loungewear,
    "heels": footwear, "flats": footwear, "sneakers": footwear, "boots": footwear,
    "sandals": footwear, "loafers": footwear, "mules": footwear, "oxfords": footwear,
    "tote": bags, "crossbody": bags, "clutch": bags, "backpack": bags,
    "shoulder_bag": bags, "bucket_bag": bags, "satchel": bags, "mini_bag": bags,
    "jewelry": accessories, "belt": accessories, "scarf": accessories,
    "hijab": accessories, "hat": accessories, "sunglasses": accessories,
    "watch": accessories, "hair_accessory": accessories,
}


# ---------------------------------------------------------------------------
# Core pipeline logic
# ---------------------------------------------------------------------------

def _process_one(
    product_id: str,
    image_path: str,
    product_title: str,
    scraped_description: str,
    product_url: str,
    config: MDSTConfig,
    client: BedrockClient,
    checkpoint: Checkpoint,
) -> str:
    """
    Run all four layers for one product.
    Returns "complete", "paused", or "failed".
    """
    print(f"\n[pipeline] ── {product_id} ──────────────────────────────")

    try:
        # Layer 0: Classifier
        print("[pipeline] layer 0: classifier")
        classifier_result = classifier_layer.run(
            image_path, product_title, scraped_description, config, client
        )
        checkpoint.mark_done(product_id, "classifier")

        sub = classifier_result.subcategory
        cat = classifier_result.category
        item_desc = classifier_result.highlighted_item_description
        print(f"[pipeline] → {cat}/{sub}  ({item_desc[:60]}...)")

        # Gate: unknown product type — write to other.csv and pause
        if cat == "other" or sub == "other":
            reason = f"classifier returned {cat}/{sub}"
            print(f"[pipeline] ⏸ pausing — {reason}")
            Path(config.output_dir).mkdir(parents=True, exist_ok=True)
            write_other_row(config.output_dir, {
                "product_id": product_id,
                "product_title": product_title,
                "product_url": product_url,
                "image_path": image_path,
                "category": cat,
                "subcategory": sub,
                "highlighted_item_description": item_desc,
                "classifier_confidence": classifier_result.classifier_confidence,
                "classifier_notes": classifier_result.classifier_notes,
                "pause_reason": reason,
                "analysis_timestamp": datetime.now(timezone.utc).isoformat(),
            })
            checkpoint.mark_paused(product_id, reason)
            return "paused"

        physical_module = _PHYSICAL_LAYER_MAP.get(sub)
        if physical_module is None:
            reason = f"no physical layer registered for subcategory '{sub}'"
            print(f"[pipeline] ⏸ pausing — {reason}")
            Path(config.output_dir).mkdir(parents=True, exist_ok=True)
            write_other_row(config.output_dir, {
                "product_id": product_id,
                "product_title": product_title,
                "product_url": product_url,
                "image_path": image_path,
                "category": cat,
                "subcategory": sub,
                "highlighted_item_description": item_desc,
                "classifier_confidence": classifier_result.classifier_confidence,
                "classifier_notes": classifier_result.classifier_notes,
                "pause_reason": reason,
                "analysis_timestamp": datetime.now(timezone.utc).isoformat(),
            })
            checkpoint.mark_paused(product_id, reason)
            return "paused"

        # Layer 1: Physical
        print("[pipeline] layer 1: physical")
        physical_result = physical_module.run(image_path, item_desc, sub, config, client)
        checkpoint.mark_done(product_id, "physical")

        # Layer 2: Modesty
        print("[pipeline] layer 2: modesty")
        modesty_result = modesty_layer.run(image_path, item_desc, cat, sub, config, client)
        checkpoint.mark_done(product_id, "modesty")

        # Layer 3: Style
        print("[pipeline] layer 3: style")
        style_result = style_layer.run(image_path, item_desc, cat, sub, config, client)
        checkpoint.mark_done(product_id, "style")

        # Atomic write — only reached when all layers succeed
        universal = UniversalFields(
            product_id=product_id,
            product_title=product_title,
            product_url=product_url,
            scraped_description=scraped_description,
            image_path=image_path,
            category=cat,
            subcategory=sub,
            highlighted_item_description=item_desc,
            classifier_confidence=classifier_result.classifier_confidence,
            analysis_timestamp=datetime.now(timezone.utc).isoformat(),
            model_used_classifier=config.classifier_model_id,
            model_used_physical=config.physical_model_id,
            model_used_modesty=config.modesty_model_id,
            model_used_style=config.style_model_id,
            overall_confidence=round(
                (classifier_result.classifier_confidence
                 + physical_result.physical_confidence
                 + modesty_result.modesty_confidence
                 + style_result.style_confidence) / 4, 4,
            ),
        )

        Path(config.output_dir).mkdir(parents=True, exist_ok=True)
        write_row(config.output_dir, sub, universal, physical_result, modesty_result, style_result)
        print(f"[pipeline] ✓ written to {sub}.csv")
        return "complete"

    except Exception as exc:
        print(f"[pipeline] ✗ failed: {exc}")
        return "failed"


# ---------------------------------------------------------------------------
# Command: batch
# ---------------------------------------------------------------------------

def cmd_batch(args: argparse.Namespace, config: MDSTConfig) -> None:
    """
    Process a CSV file of products.

    Required CSV columns:
        product_id   — unique identifier for the product
        image_path   — absolute or relative path to the product image
        title        — product title (used by the classifier)
        description  — scraped product description (optional but recommended)
        product_url  — source URL (optional, stored as metadata)
    """
    client = BedrockClient(config)
    checkpoint = Checkpoint(config.checkpoint_file)

    with open(args.csv, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    total = len(rows)
    done = skipped = paused = failed = 0

    for i, row in enumerate(rows, 1):
        product_id = row["product_id"]
        print(f"\n[batch] {i}/{total}")

        if not args.force and checkpoint.is_fully_complete(product_id):
            print(f"[batch] {product_id}: already complete — skipping (use --force to reprocess)")
            skipped += 1
            continue

        if not args.force and checkpoint.is_paused(product_id):
            print(f"[batch] {product_id}: paused ({checkpoint.pause_reason(product_id)}) — skipping (use --force to reprocess)")
            skipped += 1
            continue

        status = _process_one(
            product_id=product_id,
            image_path=row["image_path"],
            product_title=row.get("title", ""),
            scraped_description=row.get("description", ""),
            product_url=row.get("product_url", ""),
            config=config,
            client=client,
            checkpoint=checkpoint,
        )
        if status == "complete":
            done += 1
        elif status == "paused":
            paused += 1
        else:
            failed += 1

    print(f"\n[batch] complete — processed: {done}  paused: {paused}  skipped: {skipped}  failed: {failed}  total: {total}")


# ---------------------------------------------------------------------------
# Command: single
# ---------------------------------------------------------------------------

def cmd_single(args: argparse.Namespace, config: MDSTConfig) -> None:
    """Process one product image passed as CLI flags."""
    client = BedrockClient(config)
    checkpoint = Checkpoint(config.checkpoint_file)
    _process_one(
        product_id=args.product_id,
        image_path=args.image,
        product_title=args.title,
        scraped_description=args.description,
        product_url=args.url,
        config=config,
        client=client,
        checkpoint=checkpoint,
    )


# ---------------------------------------------------------------------------
# Command: merge
# ---------------------------------------------------------------------------

def cmd_merge(args: argparse.Namespace, config: MDSTConfig) -> None:
    """Merge all per-subcategory CSVs into master_catalog.csv."""
    from output.aggregator import merge
    merge(args.input_dir, args.output)


# ---------------------------------------------------------------------------
# Command: status
# ---------------------------------------------------------------------------

def cmd_status(args: argparse.Namespace, config: MDSTConfig) -> None:
    """Show per-product layer completion from the checkpoint file."""
    path = Path(config.checkpoint_file)
    if not path.exists():
        print("No checkpoint file found. No products have been processed yet.")
        return

    with open(path) as f:
        data: dict = json.load(f)

    layers = Checkpoint.LAYERS
    complete  = [pid for pid, s in data.items() if all(s.get(l) for l in layers)]
    paused_   = {pid: s for pid, s in data.items() if s.get("_paused")}
    incomplete = {
        pid: s for pid, s in data.items()
        if not all(s.get(l) for l in layers) and not s.get("_paused")
    }

    print(f"\nCheckpoint: {path}")
    print(f"  Complete:   {len(complete)}")
    print(f"  Paused:     {len(paused_)}  (classified as 'other' — written to other.csv)")
    print(f"  Incomplete: {len(incomplete)}")
    print(f"  Total:      {len(data)}\n")

    if paused_:
        print("Paused products (downstream analysis skipped):")
        for pid, state in sorted(paused_.items()):
            print(f"  {pid}  —  {state.get('_pause_reason', 'unknown reason')}")
        print()

    if incomplete:
        print("Incomplete products (pending layers):")
        for pid, state in sorted(incomplete.items()):
            pending = [l for l in layers if not state.get(l)]
            done_layers = [l for l in layers if state.get(l)]
            print(f"  {pid}")
            print(f"    done:    {', '.join(done_layers) or 'none'}")
            print(f"    pending: {', '.join(pending)}")


# ---------------------------------------------------------------------------
# Command: retry
# ---------------------------------------------------------------------------

def cmd_retry(args: argparse.Namespace, config: MDSTConfig) -> None:
    """Re-run only products that did not fully complete (excludes paused unless --force)."""
    path = Path(config.checkpoint_file)
    if not path.exists():
        print("No checkpoint file — nothing to retry.")
        return

    with open(path) as f:
        data: dict = json.load(f)

    layers = Checkpoint.LAYERS
    incomplete_ids = {
        pid for pid, s in data.items()
        if not all(s.get(l) for l in layers) and not s.get("_paused")
    }

    paused_ids = {pid for pid, s in data.items() if s.get("_paused")}
    if args.force and paused_ids:
        print(f"--force: clearing paused state for {len(paused_ids)} product(s) and including them in retry")
        incomplete_ids |= paused_ids

    if not incomplete_ids:
        msg = "All products in checkpoint are complete or paused — nothing to retry."
        if paused_ids:
            msg += " Use --force to also retry paused (other-category) products."
        print(msg)
        return

    print(f"Found {len(incomplete_ids)} product(s) to retry...")

    client = BedrockClient(config)
    checkpoint = Checkpoint(config.checkpoint_file)

    with open(args.csv, newline="", encoding="utf-8") as f:
        rows = {row["product_id"]: row for row in csv.DictReader(f)}

    done = paused = failed = not_found = 0
    for pid in sorted(incomplete_ids):
        row = rows.get(pid)
        if row is None:
            print(f"[retry] {pid}: not found in {args.csv} — skipping")
            not_found += 1
            continue
        if args.force:
            checkpoint.clear_paused(pid)
        status = _process_one(
            product_id=pid,
            image_path=row["image_path"],
            product_title=row.get("title", ""),
            scraped_description=row.get("description", ""),
            product_url=row.get("product_url", ""),
            config=config,
            client=client,
            checkpoint=checkpoint,
        )
        if status == "complete":
            done += 1
        elif status == "paused":
            paused += 1
        else:
            failed += 1

    print(f"\n[retry] complete — succeeded: {done}  paused: {paused}  failed: {failed}  not_in_csv: {not_found}")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pipeline",
        description="MDST Pipeline — fashion product VLM analysis",
    )
    parser.add_argument(
        "--output-dir", default=None,
        help="Directory for per-subcategory CSVs (default: config.output_dir)",
    )
    parser.add_argument(
        "--region", default=None,
        help="AWS region (default: us-east-1 or MDST_AWS_REGION env var)",
    )

    sub = parser.add_subparsers(dest="command", required=True)

    # batch
    p_batch = sub.add_parser("batch", help="Process a CSV of products")
    p_batch.add_argument("--csv", required=True, help="Input CSV file path")
    p_batch.add_argument(
        "--force", action="store_true",
        help="Reprocess products already marked complete in the checkpoint",
    )

    # single
    p_single = sub.add_parser("single", help="Process one product image")
    p_single.add_argument("--image", required=True, help="Path to product image")
    p_single.add_argument("--title", default="", help="Product title")
    p_single.add_argument("--description", default="", help="Scraped product description")
    p_single.add_argument("--url", default="", help="Product URL (metadata only)")
    p_single.add_argument("--product-id", default="single_product", dest="product_id")

    # merge
    p_merge = sub.add_parser("merge", help="Merge subcategory CSVs into master_catalog.csv")
    p_merge.add_argument("--input-dir", default=None, dest="input_dir")
    p_merge.add_argument("--output", default="./output/master_catalog.csv")

    # status
    sub.add_parser("status", help="Show checkpoint progress")

    # retry
    p_retry = sub.add_parser("retry", help="Retry incomplete products from a CSV")
    p_retry.add_argument("--csv", required=True, help="Same CSV used for the original batch run")
    p_retry.add_argument(
        "--force", action="store_true",
        help="Also retry paused (other-category) products — clears their paused state first",
    )

    return parser


def main() -> None:
    parser = _build_parser()
    args = parser.parse_args()

    overrides: dict = {}
    if args.output_dir:
        overrides["output_dir"] = args.output_dir
    if args.region:
        overrides["aws_region"] = args.region

    config = MDSTConfig(**overrides)

    if args.command == "batch":
        cmd_batch(args, config)
    elif args.command == "single":
        cmd_single(args, config)
    elif args.command == "merge":
        if args.input_dir is None:
            args.input_dir = config.output_dir
        cmd_merge(args, config)
    elif args.command == "status":
        cmd_status(args, config)
    elif args.command == "retry":
        cmd_retry(args, config)


if __name__ == "__main__":
    main()
