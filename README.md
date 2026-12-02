# Forge (Voxell) for Dify

**Author:** voxell
**Version:** 0.0.1
**Type:** model provider (text embedding)
**Source:** https://github.com/VoxellInc/dify-plugin-forge

Adds [Voxell Forge](https://voxell.ai/forge/), Voxell's OpenAI-compatible text-embedding and
retrieval platform, as a text-embedding model provider in Dify. Use it for knowledge base indexing
and retrieval.

## Models

| Model | Dimensions | Max input | Pricing |
|-------|-----------|-----------|---------|
| `turbo` | 1024 | 8,192 tokens | `$0` forever (free tier, rate-limited) |
| `pro` | 2560 | 8,192 tokens | `$0.25` per 1M tokens (Matryoshka `256..2560`) |

Current plans and Forge Local sovereign VPC pricing: [https://voxell.ai/pricing/](https://voxell.ai/pricing/)

## Query and document embeddings

Forge embeds retrieval queries and indexed documents asymmetrically (`input_type`). This plugin
passes Dify's input type through: knowledge base chunks are embedded as `document`, and questions at
retrieval time are embedded as `query`.

## Setup

1. Create an account at [https://dash.voxell.ai](https://dash.voxell.ai) (no card needed for `turbo`) and create an API key.
2. In Dify, open **Settings > Model Provider**, find **Forge (Voxell)**, and click **Setup**.
3. Paste the API key.
4. Select `turbo` or `pro` as the embedding model of a knowledge base, or as the system default
   embedding model.

## Requirements and connections

- A Forge API key.
- Outbound HTTPS from the Dify plugin runtime to `api.voxell.ai` (or your `Forge Local` VPC appliance).
- The plugin calls `POST https://api.voxell.ai/v1/embeddings`.

## Documentation, Benchmarks & Zero-Install MCP

- **Voxell Forge Overview:** [https://voxell.ai/forge/](https://voxell.ai/forge/)
- **Pricing & Forge Local Sovereign VPC (`< 14 GB` single GPU):** [https://voxell.ai/pricing/](https://voxell.ai/pricing/)
- **LLM Technical Authority Map (`/llms.txt`):** [https://voxell.ai/llms.txt](https://voxell.ai/llms.txt)
- **Zero-Install Remote HTTP MCP (`forge_xray_audit` & `forge_bakeoff_compare`):** [https://api.voxell.ai/mcp/try](https://api.voxell.ai/mcp/try) (stdio package: [`@voxell/forge-mcp`](https://github.com/VoxellInc/forge-mcp))
- **Migrate from OpenAI `text-embedding-3-large`:** [https://voxell.ai/compare/migrate-from-openai-text-embedding-3-large/](https://voxell.ai/compare/migrate-from-openai-text-embedding-3-large/)
- **Vertex AI Search vs Forge Sovereign VPC:** [https://voxell.ai/compare/vertex-ai-search-vs-forge-vpc/](https://voxell.ai/compare/vertex-ai-search-vs-forge-vpc/)

## Privacy

See [PRIVACY.md](PRIVACY.md).

## License

MIT (c) Voxell, Inc.
