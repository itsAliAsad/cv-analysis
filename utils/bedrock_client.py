"""
Thin wrapper around AWS Bedrock Converse API.

Two call modes:
  converse()           — free-text response (used for classifier; returns raw string)
  converse_with_tool() — structured tool-use response (used for all attribute layers)

converse_with_tool() passes the Pydantic model's JSON schema to Bedrock as a tool
definition. The model is forced to output a valid tool call — not free text — so
field values are constrained to the enum/Literal types defined in the schema.
This is the only way to enforce schema at inference time, not just at parse time.
"""

import json
import boto3
from config import MDSTConfig


_SYSTEM = "Analyze ONLY the image provided. Do not assume or hallucinate. Describe exactly what is visually present."


class BedrockClient:
    def __init__(self, config: MDSTConfig):
        self.config = config
        self._client = boto3.client(
            "bedrock-runtime", region_name=config.aws_region
        )

    def _log_usage(self, response: dict) -> None:
        usage = response.get("usage", {})
        if usage:
            print(
                f"[bedrock] tokens — in: {usage.get('inputTokens', 0):,}  "
                f"out: {usage.get('outputTokens', 0):,}"
            )

    def converse(
        self,
        model_id: str,
        image_bytes: bytes,
        image_format: str,
        prompt: str,
        system_prompt: str = _SYSTEM,
        max_tokens: int | None = None,
    ) -> str:
        """Free-text response. Used only for the classifier."""
        content = [
            {"image": {"format": image_format, "source": {"bytes": image_bytes}}},
            {"text": prompt},
        ]
        response = self._client.converse(
            modelId=model_id,
            messages=[{"role": "user", "content": content}],
            inferenceConfig={
                "maxTokens": max_tokens or self.config.max_tokens,
                "temperature": self.config.temperature,
            },
            system=[{"text": system_prompt}],
        )
        self._log_usage(response)
        return response["output"]["message"]["content"][0]["text"].strip()

    def converse_with_tool(
        self,
        model_id: str,
        image_bytes: bytes,
        image_format: str,
        prompt: str,
        tool_name: str,
        tool_description: str,
        json_schema: dict,
        system_prompt: str = _SYSTEM,
        max_tokens: int | None = None,
    ) -> dict:
        """
        Structured response via Bedrock tool use.
        The model MUST populate the tool call — it cannot return free text.
        json_schema is the inputSchema for the tool, derived from the Pydantic
        model via model.model_json_schema(). Field enums in the schema constrain
        what the model can output, enforcing Literal types at inference time.
        Returns the parsed tool input dict.
        """
        content = [
            {"image": {"format": image_format, "source": {"bytes": image_bytes}}},
            {"text": prompt},
        ]
        response = self._client.converse(
            modelId=model_id,
            messages=[{"role": "user", "content": content}],
            inferenceConfig={
                "maxTokens": max_tokens or self.config.max_tokens,
                "temperature": self.config.temperature,
            },
            system=[{"text": system_prompt}],
            toolConfig={
                "tools": [
                    {
                        "toolSpec": {
                            "name": tool_name,
                            "description": tool_description,
                            "inputSchema": {"json": json_schema},
                        }
                    }
                ],
                # Force the model to use the tool — no free-text fallback.
                "toolChoice": {"tool": {"name": tool_name}},
            },
        )
        self._log_usage(response)

        for block in response["output"]["message"]["content"]:
            if block.get("toolUse", {}).get("name") == tool_name:
                return block["toolUse"]["input"]

        raise RuntimeError(f"Model did not return a tool call for '{tool_name}'")
