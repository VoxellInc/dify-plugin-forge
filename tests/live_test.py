"""Live check against Forge. Needs FORGE_API_KEY in the environment. Not packaged."""

import os
import sys
from pathlib import Path

import yaml
from dify_plugin.entities.model import AIModelEntity, EmbeddingInputType, FetchFrom
from dify_plugin.errors.model import CredentialsValidateFailedError

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from models.text_embedding.text_embedding import ForgeTextEmbeddingModel  # noqa: E402


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


schemas = []
for name in ("turbo", "pro", "ultra"):
    data = yaml.safe_load((ROOT / "models/text_embedding" / f"{name}.yaml").read_text())
    data["fetch_from"] = FetchFrom.PREDEFINED_MODEL
    schemas.append(AIModelEntity(**data))

m = ForgeTextEmbeddingModel(schemas)
creds = {"api_key": os.environ["FORGE_API_KEY"]}

m.validate_credentials("turbo", creds)
print("validate_credentials(turbo): ok")
try:
    m.validate_credentials("turbo", {"api_key": "vf_sk_invalid"})
    print("bad key: UNEXPECTEDLY ACCEPTED")
except CredentialsValidateFailedError as e:
    print("bad key rejected:", e)

docs = [
    "A knowledge graph links entities by typed relations.",
    "Bananas are rich in potassium.",
]
q = "what is a knowledge graph"
for model in ("turbo", "pro", "ultra"):
    d = m.invoke(model, creds, docs, input_type=EmbeddingInputType.DOCUMENT)
    qq = m.invoke(model, creds, [q], input_type=EmbeddingInputType.QUERY)
    qd = m.invoke(model, creds, [q], input_type=EmbeddingInputType.DOCUMENT)
    print(
        f"{model}: dim={len(d.embeddings[0])} n={len(d.embeddings)} tokens={d.usage.total_tokens} "
        f"price={d.usage.total_price} {d.usage.currency} | "
        f"query-vs-doc-mode same text cos={dot(qq.embeddings[0], qd.embeddings[0]):.4f} | "
        f"cos(query, relevant)={dot(qq.embeddings[0], d.embeddings[0]):.4f} "
        f"cos(query, irrelevant)={dot(qq.embeddings[0], d.embeddings[1]):.4f}"
    )

long = "word " * 9000
r = m.invoke("turbo", creds, [long, "short"])
print("over-limit input truncated and embedded:", len(r.embeddings), "vectors")
print("get_num_tokens:", m.get_num_tokens("turbo", creds, docs))
