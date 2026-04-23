"""
Atomic retry decorator with exponential backoff.
Each layer call is wrapped with this — the layer either fully succeeds
or is retried from scratch. No partial writes happen between layers.
"""

import json
import time
import functools
from pathlib import Path
from typing import Callable, Any


def with_retry(max_retries: int, backoff_base: int = 2):
    """Retry a layer call up to max_retries times with exponential backoff."""
    def decorator(fn: Callable) -> Callable:
        @functools.wraps(fn)
        def wrapper(*args, **kwargs) -> Any:
            last_exc: Exception | None = None
            for attempt in range(max_retries):
                try:
                    return fn(*args, **kwargs)
                except Exception as exc:
                    last_exc = exc
                    wait = backoff_base ** attempt
                    print(f"[retry] {fn.__name__} failed (attempt {attempt + 1}/{max_retries}): {exc}")
                    if attempt < max_retries - 1:
                        print(f"[retry] waiting {wait}s before retry...")
                        time.sleep(wait)
            raise RuntimeError(
                f"{fn.__name__} failed after {max_retries} attempts"
            ) from last_exc
        return wrapper
    return decorator


class Checkpoint:
    """
    Tracks which layers have completed for each product_id.
    Allows interrupted runs to resume without reprocessing.

    File format:
    {
      "product_id_1": {"classifier": true, "physical": true, "modesty": false},
      "product_id_2": {"classifier": true}
    }
    """

    LAYERS = ("classifier", "physical", "modesty", "style")

    def __init__(self, filepath: str):
        self._path = Path(filepath)
        self._path.parent.mkdir(parents=True, exist_ok=True)
        self._data: dict = self._load()

    def _load(self) -> dict:
        if self._path.exists():
            with open(self._path, "r") as f:
                return json.load(f)
        return {}

    def _save(self) -> None:
        with open(self._path, "w") as f:
            json.dump(self._data, f, indent=2)

    def is_done(self, product_id: str, layer: str) -> bool:
        return self._data.get(product_id, {}).get(layer, False)

    def mark_done(self, product_id: str, layer: str) -> None:
        self._data.setdefault(product_id, {})[layer] = True
        self._save()

    def is_fully_complete(self, product_id: str) -> bool:
        return all(self.is_done(product_id, layer) for layer in self.LAYERS)

    def pending_layers(self, product_id: str) -> list[str]:
        return [l for l in self.LAYERS if not self.is_done(product_id, l)]

    # --- Paused state ---
    # Products classified as "other" are written to other.csv and paused here.
    # They are skipped by batch and retry unless --force is passed.

    def mark_paused(self, product_id: str, reason: str) -> None:
        self._data.setdefault(product_id, {})["_paused"] = True
        self._data[product_id]["_pause_reason"] = reason
        self._save()

    def is_paused(self, product_id: str) -> bool:
        return bool(self._data.get(product_id, {}).get("_paused", False))

    def pause_reason(self, product_id: str) -> str:
        return self._data.get(product_id, {}).get("_pause_reason", "")

    def clear_paused(self, product_id: str) -> None:
        entry = self._data.get(product_id, {})
        entry.pop("_paused", None)
        entry.pop("_pause_reason", None)
        self._save()
