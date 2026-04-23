"""
Parsing and schema utilities.

parse_flat_response  — used only by the classifier (free-text response).
build_tool_schema    — strips internal pipeline fields from a Pydantic model's
                       JSON schema before sending it to Bedrock as a tool
                       definition. The model never needs to fill physical_confidence,
                       modesty_confidence, etc. — those are pipeline metadata.
All attribute layers use converse_with_tool() instead of free-text parsing,
so Pydantic Literals are enforced at inference time via Bedrock's toolChoice.
"""

from typing import Any


def parse_flat_response(response: str) -> dict[str, str]:
    """
    Parse a VLM response of the form:
        KEY: value
        KEY2: value with colons: inside
    Returns a dict of uppercased keys to raw string values.
    Lines without a colon are skipped.
    """
    result: dict[str, str] = {}
    for line in response.strip().splitlines():
        line = line.strip()
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        result[key.strip().upper()] = value.strip()
    return result


def safe_float(value: str, default: float = 0.0) -> float:
    try:
        return max(0.0, min(1.0, float(value)))
    except (ValueError, TypeError):
        return default


_PIPELINE_FIELDS = {
    "physical_confidence", "modesty_confidence", "style_confidence",
    "classifier_confidence",
}


def _resolve_refs(node: Any, defs: dict) -> Any:
    """
    Recursively inline all $ref entries using $defs.
    Bedrock's tool API does not resolve JSON Schema $ref — schemas must be
    fully inlined before sending.
    """
    if isinstance(node, dict):
        if "$ref" in node:
            ref_key = node["$ref"].split("/")[-1]
            return _resolve_refs(defs.get(ref_key, {}), defs)
        return {
            k: _resolve_refs(v, defs)
            for k, v in node.items()
            if k != "$defs"
        }
    if isinstance(node, list):
        return [_resolve_refs(item, defs) for item in node]
    return node


def build_tool_schema(model_cls, extra_exclude: set[str] | None = None) -> dict:
    """
    Derive a Bedrock-compatible tool inputSchema from a Pydantic model class.

    - Resolves all $ref/$defs so the schema is fully inlined (Bedrock requirement).
    - Strips pipeline-internal fields (confidence scores etc.) that the model
      should never fill — those are assigned by the pipeline itself.
    - The enum arrays in the resulting schema constrain the model's output to
      exactly the values in your Pydantic Literal types. Bedrock rejects any
      value outside the enum before the response reaches Python.
    - For float fields with ge/le constraints, Bedrock enforces minimum/maximum,
      so OccasionSuitability floats are bounded to [0.0, 1.0] at inference time.
    """
    raw = model_cls.model_json_schema()
    defs = raw.get("$defs", {})
    schema = _resolve_refs(raw, defs)

    exclude = _PIPELINE_FIELDS | (extra_exclude or set())
    props = schema.get("properties", {})
    required = schema.get("required", [])

    return {
        "type": "object",
        "properties": {k: v for k, v in props.items() if k not in exclude},
        "required": [r for r in required if r not in exclude],
    }


def parse_pipe_list(value: str) -> list[str]:
    """Parse pipe-delimited or comma-delimited list, stripping brackets."""
    value = value.strip("[]").strip()
    if not value or value.lower() in {"none", "unclear", "not_applicable", ""}:
        return []
    sep = "|" if "|" in value else ","
    return [item.strip().lower().replace(" ", "_") for item in value.split(sep) if item.strip()]
