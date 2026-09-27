from typing import Optional

import requests
from dify_plugin import OAICompatEmbeddingModel
from dify_plugin.entities.model import EmbeddingInputType
from dify_plugin.entities.model.text_embedding import TextEmbeddingResult

DEFAULT_ENDPOINT_URL = "https://api.voxell.ai/v1"
# Forge rejects a single input longer than 32,000 characters.
MAX_INPUT_CHARS = 32000
REQUEST_TIMEOUT = (10, 300)


class ForgeTextEmbeddingModel(OAICompatEmbeddingModel):
    """Forge text embeddings over the OpenAI-compatible /v1/embeddings endpoint.

    Differs from the generic OpenAI-compatible model in one way: it forwards
    Dify's input type, so retrieval queries are embedded with input_type=query
    and indexed chunks with input_type=document.
    """

    def _invoke(
        self,
        model: str,
        credentials: dict,
        texts: list[str],
        user: Optional[str] = None,
        input_type: EmbeddingInputType = EmbeddingInputType.DOCUMENT,
    ) -> TextEmbeddingResult:
        endpoint_url = self._embeddings_url(credentials)
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {credentials['api_key']}",
        }

        context_size = self._get_context_size(model, credentials)
        max_chunks = self._get_max_chunks(model, credentials)

        inputs = []
        for text in texts:
            num_tokens = self._get_num_tokens_by_gpt2(text)
            if num_tokens >= context_size:
                text = text[: int(len(text) * context_size // num_tokens)]
            inputs.append(text[:MAX_INPUT_CHARS])

        embeddings: list[list[float]] = []
        used_tokens = 0
        for start in range(0, len(inputs), max_chunks):
            payload = {
                "model": model,
                "input": inputs[start : start + max_chunks],
                "encoding_format": "float",
                "input_type": (
                    "query" if input_type == EmbeddingInputType.QUERY else "document"
                ),
            }
            if user:
                payload["user"] = user

            response = requests.post(
                endpoint_url, headers=headers, json=payload, timeout=REQUEST_TIMEOUT
            )
            response.raise_for_status()
            data = response.json()

            embeddings += [
                item["embedding"]
                for item in sorted(data["data"], key=lambda d: d["index"])
            ]
            used_tokens += data["usage"]["total_tokens"]

        usage = self._calc_response_usage(
            model=model, credentials=credentials, tokens=used_tokens
        )
        return TextEmbeddingResult(embeddings=embeddings, usage=usage, model=model)

    def validate_credentials(self, model: str, credentials: dict) -> None:
        credentials = {**credentials, "endpoint_url": self._base_url(credentials)}
        super().validate_credentials(model, credentials)

    @staticmethod
    def _base_url(credentials: dict) -> str:
        return (credentials.get("endpoint_url") or DEFAULT_ENDPOINT_URL).rstrip("/")

    @classmethod
    def _embeddings_url(cls, credentials: dict) -> str:
        return f"{cls._base_url(credentials)}/embeddings"
