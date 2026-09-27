# Forge (Voxell) for Dify

**Author:** voxell
**Version:** 0.0.1
**Type:** model provider (text embedding)
**Source:** https://github.com/VoxellInc/dify-plugin-forge

Adds [Forge](https://voxell.ai/forge), Voxell's OpenAI-compatible embedding API, as a text-embedding
model provider in Dify. Use it for knowledge base indexing and retrieval.

## Models

| Model | Dimensions | Max input |
|-------|-----------|-----------|
| `turbo` | 1024 | 8,192 tokens |
| `pro` | 2560 | 8,192 tokens |
| `ultra` | 4096 | 8,192 tokens |

`turbo` is free and rate-limited; `pro` and `ultra` are billed per token. Current prices:
https://voxell.ai/pricing

## Query and document embeddings

Forge embeds retrieval queries and indexed documents differently (`input_type`). This plugin passes
Dify's input type through: knowledge base chunks are embedded as `document`, and the question at
retrieval time is embedded as `query`. The generic OpenAI-API-compatible provider sends neither, so
queries are embedded as documents.

## Setup

1. Create an account at https://dash.voxell.ai (no card needed for `turbo`) and create an API key.
2. In Dify, open **Settings > Model Provider**, find **Forge (Voxell)**, and click **Setup**.
3. Paste the API key. Leave **API Base URL** empty to use `https://api.voxell.ai/v1`.
4. Select a Forge model as the embedding model of a knowledge base, or as the system default
   embedding model.

## Requirements and connections

- A Forge API key.
- Outbound HTTPS from the Dify plugin runtime to `api.voxell.ai` (or the API Base URL you set).
- The plugin calls only `POST {API Base URL}/embeddings`.

## Privacy

See [PRIVACY.md](PRIVACY.md).

## License

MIT
