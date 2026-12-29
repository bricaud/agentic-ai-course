---
title: "Prompting: links from the slides"
---
# Links from the slides

## Part 1: Basics

### Writing prompts
- [How I use LLMs](https://www.youtube.com/watch?v=EWvNQjAaOHw), Karpathy (video)
- [Best practices for prompt engineering](https://claude.com/resources/articles/best-practices-for-prompt-engineering), Anthropic
- [When "A Helpful Assistant" Is Not Really Helpful](https://arxiv.org/abs/2311.10054), Zheng et al. 2024. Do roles improve the answers?
- [A nice long ramble session](https://x.com/karpathy/status/2079610838143623371), Karpathy on X, July 2026
- [Chain complex prompts](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/chain-prompts), Anthropic
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), Anthropic 2024
- [AI Chains](https://arxiv.org/abs/2110.01691), Wu, Terry & Cai 2022

### How LLMs work
- [How LLMs work](https://www.mlvisualization.com/visualizations/how-llms-work), interactive visualization
- [Transformer Explainer](https://poloclub.github.io/transformer-explainer/), GPT-2 running in your browser ([paper](https://arxiv.org/abs/2408.04619))
- [The Curious Case of Neural Text Degeneration](https://arxiv.org/abs/1904.09751), Holtzman et al. 2020. Introduces top-p sampling.

### The cost of context
- [Token prices](https://platform.claude.com/docs/en/about-claude/pricing) and [prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching), Anthropic
- [Model comparison, with prices](https://artificialanalysis.ai/), Artificial Analysis
- [Review of a "caveman" prompting skill](https://andrew.ooo/posts/caveman-claude-code-skill-token-savings-review/)

### Long context and focus
- [Needle in a haystack test](https://github.com/gkamradt/LLMTest_NeedleInAHaystack), Kamradt 2023
- [Lost in the Middle](https://arxiv.org/abs/2307.03172), Liu et al. 2023
- [LLMs Can Be Easily Distracted by Irrelevant Context](https://arxiv.org/abs/2302.00093), Shi et al. 2023
- [Context Rot](https://research.trychroma.com/context-rot), Hong, Troynikov & Huber 2025
- [CogniLoad](https://arxiv.org/abs/2509.18458), 2025

### Sycophancy
- [Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548), Sharma et al. 2023
- [Sycophancy in GPT-4o](https://openai.com/index/sycophancy-in-gpt-4o/), OpenAI 2025

### Reasoning
- [Large Language Models are Zero-Shot Reasoners](https://arxiv.org/abs/2205.11916), Kojima et al. 2022
- [Chain-of-Thought Prompting](https://arxiv.org/abs/2201.11903), Wei et al. 2022

### Numbers and code
- [PAL: Program-aided Language Models](https://arxiv.org/abs/2211.10435), Gao et al. 2022
- [Program of Thoughts Prompting](https://arxiv.org/abs/2211.12588), Chen et al. 2022

### Running a small model yourself
- [Google Colab](https://colab.research.google.com/), notebooks in your browser, and the [Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) model card
- [vLLM quickstart](https://docs.vllm.ai/en/latest/getting_started/quickstart.html), Linux with an NVIDIA GPU
- [Ollama documentation](https://docs.ollama.com/) and [LM Studio](https://lmstudio.ai/), for Windows, macOS and Linux

## Part 2: Advanced

### Markdown files as memory
- [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), Karpathy 2026
- [Build an LLM Knowledge Base That Actually Compounds](https://archonhq.ai/p/build-an-llm-knowledge-base-that), Szalinski 2026

### Planning and interviews
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices), Anthropic. Planning, `CLAUDE.md`, and letting Claude interview you.
- [grill-me and other skills](https://github.com/mattpocock/skills), Matt Pocock
- [Plan-and-Solve Prompting](https://arxiv.org/abs/2305.04091), Wang et al. 2023
- [Eliciting Human Preferences with Language Models](https://arxiv.org/abs/2310.11589), Li et al. 2023. The model asks the questions.

### Delegating
- [Single-Agent LLMs Outperform Multi-Agent Systems on Multi-Hop Reasoning Under Equal Thinking Token Budgets](https://arxiv.org/abs/2604.02460), 2026

### Safety and risks
- [OpenClaw](https://openclaw.ai/), an autonomous agent on your computer
- [Indirect prompt injection](https://arxiv.org/abs/2302.12173), Greshake et al. 2023
- [Agent intrusion: technical timeline](https://huggingface.co/blog/agent-intrusion-technical-timeline), Hugging Face
