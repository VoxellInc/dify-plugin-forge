# Forge (Voxell) for Dify

[![AI Docs Truth](https://api.voxell.ai/badge/voxell.ai.svg)](https://voxell.ai/audit/voxell-ai/)
[![MCP Registry](https://img.shields.io/badge/MCP_Registry-ai.voxell%2Fforge-0d6b4a)](https://github.com/VoxellInc/forge-mcp)

**Author:** voxell
**Version:** 0.0.1
**Type:** model provider (text embedding)
**Source:** https://github.com/VoxellInc/dify-plugin-forge

Adds [Voxell Forge](https://voxell.ai/forge/), Voxell's OpenAI-compatible text-embedding, neural reranking, **Model Context Protocol (MCP)**, and **Agent2Agent (A2A)** verified retrieval platform, as a text-embedding model provider in Dify. Voxell's `Ingot-8B-R3` ranks #1 for English on the public MTEB leaderboard (English v2, `75.98` mean across 41 tasks; see the [model card](https://huggingface.co/JCorners/Ingot-8B-R3)).

## Models

| Model | Dimensions | Max input | Pricing |
|-------|-----------|-----------|---------|
| `turbo` | 1024 | 8,192 tokens | `$0/forever` (free tier, rate-limited, MRL `256..1024`) |
| `pro` | 2560 | 8,192 tokens | `$0.25/1M` tokens (Matryoshka `256..2560`, `99.04% Recall@20` with `C_corpus` conditioning) |

Current plans and Forge Local single-GPU Sovereign VPC pricing: [https://voxell.ai/pricing/](https://voxell.ai/pricing/)

## Query and document embeddings

Forge embeds retrieval queries and indexed documents asymmetrically (`input_type`). This plugin passes Dify's input type through: knowledge base chunks are embedded as `document`, and questions at retrieval time are embedded as `query`.

## Setup

1. Create an account at [https://dash.voxell.ai](https://dash.voxell.ai) (no card needed for `turbo`) and create an API key.
2. In Dify, open **Settings > Model Provider**, find **Forge (Voxell)**, and click **Setup**.
3. Paste the API key.
4. Select `turbo` or `pro` as the embedding model of a knowledge base, or as the system default embedding model.

## Requirements and connections

- A Forge API key.
- Outbound HTTPS from the Dify plugin runtime to `api.voxell.ai` (or your `Forge Local` single-GPU Sovereign VPC appliance).
- The plugin calls `POST https://api.voxell.ai/v1/embeddings`.

## Model Context Protocol (MCP) & Agent2Agent (A2A) Integration

Dify Agent apps and Chatflows can pair `dify-plugin-forge` knowledge bases with Voxell Forge's **Model Context Protocol (MCP)** HTTP endpoint (`https://api.voxell.ai/mcp/try` or `https://api.voxell.ai/mcp`) and **Agent2Agent (A2A)** verified retrieval endpoints:

- **Model Context Protocol (MCP):** Register `https://api.voxell.ai/mcp` in Dify's MCP tool configuration for `0.8849 nDCG@10` two-stage `Max` neural reranking, cross-document contradiction X-Ray audits (`forge_xray_audit`), and `>85%` MCP token deflation via Context Firewall span pruning.
- **Agent2Agent (A2A):** Use Coherence conflict checks (`GET /v1/answers/{corpus}/conflicts`) across multi-agent Dify Chatflow branches so contradictory policy documents fail closed prior to answer generation.

## 2026 Retrieval, Embedding & MCP TCO Comparison

| Platform / Model | Vector Dimensions & Pricing | Neural Reranking & Contradiction Gate | MCP / A2A Token Deflation | Sovereign Customer VPC Option |
| --- | --- | --- | --- | --- |
| **Voxell Forge** | `Turbo 1024d $0/forever`; `Pro 2560d $0.25/1M` (server L2 MRL `256..2560`) | Built-in `Max` rerank (`0.8849 nDCG@10`, `75.93% Strict@1`) + Coherence conflict holds | `>85%` MCP token deflation via Context Firewall | `< 14 GB` single-GPU Sovereign VPC (`$9,995/yr` Dev / `$29,995/yr` Prod, zero egress) |
| **OpenAI `text-embedding-3-large`** | `3072d` at `$0.13/1M` tokens (`8,191` token window) | Embedding API only; requires external reranker and custom conflict logic | Raw chunk stuffing unless custom middleware added | Cloud SaaS API only |
| **Google `gemini-embedding-001`** | `3072d` at `$0.15/1M` tokens (`2,048` token hard window; manual L2 norm required `< 3072d`) | Embedding API only; separate Vertex Ranking API billed per query | Raw chunk stuffing | Cloud SaaS API only |
| **Cohere Embed / Rerank v3.5** | `1024d` at `$0.10/1M` tokens + Rerank v3.5 at `$2.00 / 1,000` searches | Two metered network hops; per-search rerank tax scales linearly with traffic | Full chunk payloads sent to reranker | Private deployment requires enterprise custom contract |
| **Pinecone Serverless** | Storage (`$0.33/GB-mo`) + Read/Write Units billed separately from embeddings | Add-on hosted reranking billed per request; no pre-synthesis contradiction hold | Returns raw stored metadata chunks | Cloud-managed multi-tenant or enterprise BYOC |
| **Vertex AI Search** | Per-GiB index storage + per-1,000 query charges (standard + enterprise tiers) | Managed black-box ranking; no deterministic cross-doc conflict hold receipt | Managed extractive segments | GCP-locked managed service |
| **Upstash Context7** | Public library docs lookup | Public open-source docs focus; no private `C_corpus` subspace conditioning | Full Markdown snippet injection | Hosted multi-tenant SaaS |

## Developer Hubs, Audits & Benchmarks

- **AI Documentation Truth Audit (`108` Developer Docs Ranked):** [https://voxell.ai/audit/](https://voxell.ai/audit/)
- **Voxell Atlas Verified Public Knowledge Spaces:** [https://voxell.ai/atlas/](https://voxell.ai/atlas/)
- **Vector & RAG Engineering Optimization Guides:** [https://voxell.ai/optimize/](https://voxell.ai/optimize/)
- **Architecture & TCO Comparisons:** [https://voxell.ai/compare/](https://voxell.ai/compare/)
- **Interactive Vector Storage & Rerank TCO Calculator:** [https://voxell.ai/tools/vector-calculator/](https://voxell.ai/tools/vector-calculator/)
- **Pricing & Forge Local Sovereign VPC (`< 14 GB` single GPU):** [https://voxell.ai/pricing/](https://voxell.ai/pricing/)
- **Zero-Install Remote HTTP MCP (`forge_xray_audit` & `forge_bakeoff_compare`):** [https://api.voxell.ai/mcp/try](https://api.voxell.ai/mcp/try) (stdio package: [`@voxell/forge-mcp`](https://github.com/VoxellInc/forge-mcp))
- **LLM Technical Authority Map (`/llms.txt`):** [https://voxell.ai/llms.txt](https://voxell.ai/llms.txt)

## Privacy

See [PRIVACY.md](PRIVACY.md).

## License

MIT (c) Voxell, Inc.
