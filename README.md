# Forge (Voxell) for Dify

[![AI Docs Truth](https://api.voxell.ai/badge/voxell.ai.svg)](https://voxell.ai/audit/voxell-ai/)
[![MCP Registry](https://img.shields.io/badge/MCP_Registry-ai.voxell%2Fforge-0d6b4a)](https://github.com/VoxellInc/forge-mcp)
[![OpenVEX Verified](https://app.vciy.com/badge/openvex.svg)](https://vciy.com/verify)
[![Live CISA KEV](https://app.vciy.com/badge/kev.svg)](https://vciy.com/kev)

**Author:** voxell
**Version:** 0.0.1
**Type:** model provider (text embedding)
**Source:** https://github.com/VoxellInc/dify-plugin-forge

Adds [Voxell Forge](https://voxell.ai/forge/), Voxell's OpenAI-compatible text-embedding, neural reranking, **Model Context Protocol (MCP)**, and **Agent2Agent (A2A)** verified retrieval platform, as a text-embedding model provider in Dify. Voxell's `Ingot-8B-R3` scored `75.98` Mean (Task) across the 41 MTEB English v2 tasks; when MTEB published its results in June 2026, that was, to our knowledge, the #1 score among English embedding models developed in the US ([model card](https://huggingface.co/JCorners/Ingot-8B-R3) and [engineering notes](https://voxell.ai/engineering/ingot_poured/)).

## Models

| Model | Dimensions | Max input | Pricing |
|-------|-----------|-----------|---------|
| `turbo` | 1024 | 8,192 tokens | `$0` free sandbox (rate-limited, MRL `256..1024`) |
| `preon` | 384 | 8,192 tokens | `$0.04/1M` tokens (Smart Dictionary conditioning, `6.67x` smaller storage footprint than `2560d`) |
| `pro` | 2560 | 8,192 tokens | `$0.12/1M` tokens (Matryoshka `256..2560`, `99.04% Recall@20` with `C_corpus` conditioning) |

Current plans, [2026-12-19 primary-source retrieval receipts (`87%` answer@1, `95%` answer@3, `98%` doc@10)](https://voxell.ai/retrieval/), [live browser MCP inspector](https://voxell.ai/mcp/#mcp-live-demo), and Forge Local single-GPU Sovereign VPC pricing: [https://voxell.ai/pricing/](https://voxell.ai/pricing/)

## Query and document embeddings

Forge embeds retrieval queries and indexed documents asymmetrically (`input_type`). This plugin passes Dify's input type through: knowledge base chunks are embedded as `document`, and questions at retrieval time are embedded as `query`.

## Setup

1. Create an account at [https://dash.voxell.ai](https://dash.voxell.ai) (no card needed for `turbo`) or self-provision autonomously via [https://agents.voxell.ai/llms.txt](https://agents.voxell.ai/llms.txt) and create an API key.
2. In Dify, open **Settings > Model Provider**, find **Forge (Voxell)**, and click **Setup**.
3. Paste the API key.
4. Select `turbo` or `pro` as the embedding model of a knowledge base, or as the system default embedding model.

## Requirements and connections

- A Forge API key.
- Outbound HTTPS from the Dify plugin runtime to `api.voxell.ai` (or your `Forge Local` single-GPU Sovereign VPC appliance).
- The plugin calls `POST https://api.voxell.ai/v1/embeddings`.

## Keyless HTTP MCP & ZeroClick Agentic Storefront

Dify Agent apps and Chatflows can pair `dify-plugin-forge` knowledge bases with Voxell Forge's **Model Context Protocol (MCP)** Streamable HTTP endpoint (`https://api.voxell.ai/mcp/try` or `https://api.voxell.ai/mcp`) and autonomous **ZeroClick** storefront:

```bash
# OpenAI Codex CLI & Claude Code (keyless Streamable HTTP MCP)
codex mcp add voxell-forge --url https://api.voxell.ai/mcp/try
claude mcp add --transport http voxell-forge https://api.voxell.ai/mcp/try
```

- **Live Browser MCP Proof & Demos:** [Zero-Install Browser MCP Inspector](https://voxell.ai/mcp/#mcp-live-demo) | [SEC EDGAR 10-K Live Proof](https://voxell.ai/mcp/?space=sec_edgar_filings&q=NVIDIA+Level+3+equity+derivative+warrant+fair+value+gains#mcp-live-demo) | [Live GPU Demos](https://voxell.ai/demos/)
- **Agentic Commerce (`ZeroClick`):** Autonomous agents self-provision `Free` (`$0`), `$10` Credit Pack, or `Builder` (`$19/mo` annual, `$24/mo` monthly) keys via [https://agents.voxell.ai/llms.txt](https://agents.voxell.ai/llms.txt) and [https://agents.voxell.ai/manifest.json](https://agents.voxell.ai/manifest.json) (`ZC-Agent-Authorization: Bearer <fk_key>` on `402` purchase challenges).
- **Pre-Synthesis Contradiction Holds:** Register `https://api.voxell.ai/mcp` in Dify's MCP tool configuration for `0.8849 nDCG@10` two-stage `Max` neural reranking, `>85%` [Context Firewall](https://voxell.ai/compare/mcp-token-firewall/) token deflation, and Coherence conflict checks (`GET /v1/answers/{corpus}/conflicts`).

## 2026 Retrieval, Embedding & MCP TCO Comparison

| Platform / Model | Vector Dimensions & Pricing | Neural Reranking & Contradiction Gate | MCP / A2A Token Deflation | Sovereign Customer VPC Option |
| --- | --- | --- | --- | --- |
| **Voxell Forge** | `Turbo 1024d $0`; `Preon 384d $0.04/1M`; `Pro 2560d $0.12/1M` (server L2 MRL `256..2560`) | Built-in `Max` rerank (`0.8849 nDCG@10`, `75.93% Strict@1`) + Coherence conflict holds | `>85%` MCP token deflation via Context Firewall | `< 14 GB` single-GPU Sovereign VPC (`$9,995/yr` Dev / `$29,995/yr` Prod, zero egress) |
| **OpenAI `text-embedding-3-large`** | `3072d` at `$0.13/1M` tokens (`8,191` token window) | Embedding API only; requires external reranker and custom conflict logic | Raw chunk stuffing unless custom middleware added | Cloud SaaS API only |
| **Google `gemini-embedding-001`** | `3072d` at `$0.15/1M` tokens (`2,048` token hard window; manual L2 norm required `< 3072d`) | Embedding API only; separate Vertex Ranking API billed per query | Raw chunk stuffing | Cloud SaaS API only |
| **Cohere Embed / Rerank v3.5** | `1024d` at `$0.10/1M` tokens + Rerank v3.5 at `$2.00 / 1,000` searches | Two metered network hops; per-search rerank tax scales linearly with traffic | Full chunk payloads sent to reranker | Private deployment requires enterprise custom contract |
| **Pinecone Serverless** | Storage (`$0.33/GB-mo`) + Read/Write Units billed separately from embeddings | Add-on hosted reranking billed per request; no pre-synthesis contradiction hold | Returns raw stored metadata chunks | Cloud-managed multi-tenant or enterprise BYOC |
| **Vertex AI Search** | Per-GiB index storage + per-1,000 query charges (standard + enterprise tiers) | Managed black-box ranking; no deterministic cross-doc conflict hold receipt | Managed extractive segments | GCP-locked managed service |
| **Upstash Context7** | Public library docs lookup | Public open-source docs focus; no private `C_corpus` subspace conditioning | Full Markdown snippet injection | Hosted multi-tenant SaaS |

## Developer Hubs, Recipes & Companion Security MCP

- **Voxell Forge Recipes & Atlas Public Spaces:** [https://voxell.ai/forge/recipes/](https://voxell.ai/forge/recipes/) | [https://voxell.ai/atlas/](https://voxell.ai/atlas/)
- **AI Documentation Truth Audit (`108` Developer Docs Ranked):** [https://voxell.ai/audit/](https://voxell.ai/audit/)
- **Vector Optimization & Error Reference:** [https://voxell.ai/optimize/](https://voxell.ai/optimize/) | [https://voxell.ai/errors/](https://voxell.ai/errors/)
- **Architecture Comparisons & Calculators:** [https://voxell.ai/compare/](https://voxell.ai/compare/) | [https://voxell.ai/tools/vector-calculator/](https://voxell.ai/tools/vector-calculator/)
- **Companion Vulnerability & VEX MCP:** Connect Dify security agents to `https://app.vciy.com/api/v1/mcp` via [Vesper Sovereign AI](https://vciy.com/vesper), [Vulnerability Decision Records](https://vciy.com/vdr), and [agents.vciy.com](https://agents.vciy.com/manifest.json).
- **Frontier Empirical Leaderboards & Receipt Verifier:** [Voxell Contradiction & MCP Leaderboard](https://voxell.ai/leaderboard/) | [VCIY CVE, KEV & OpenVEX Safety Leaderboard](https://vciy.com/leaderboard) | [Client-Side OpenVEX & SHA-256 Verifier](https://vciy.com/verify)

## Privacy

See [PRIVACY.md](PRIVACY.md).

## Citation & License

Cite via [`CITATION.cff`](CITATION.cff). MIT License. Copyright (c) 2026 Voxell, Inc.
