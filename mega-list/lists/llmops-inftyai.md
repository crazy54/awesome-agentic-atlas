# LLMOps (InftyAI)

🎉 An awesome & curated list of best LLMOps tools.

Curated by **[InftyAI/Awesome-LLMOps](https://github.com/InftyAI/Awesome-LLMOps)** — all credit for the selection belongs there. This page adds stars, platform evidence, an install line and a screenshot to each entry.

278 entries · 276 distinct repos · 26 sections

[← back to the mega list](../README.md)

|   |   |   |
|---|---|---|
| <a href="https://github.com/ollama/ollama"><img src="https://opengraph.githubassets.com/1/ollama/ollama" width="260"></a> | <a href="https://github.com/ggml-org/llama.cpp"><img src="https://github.com/user-attachments/assets/88726b48-1713-48aa-a525-95a02e78afc4" width="260"></a> | <a href="https://github.com/vllm-project/vllm"><img src="https://opengraph.githubassets.com/1/vllm-project/vllm" width="260"></a> |
| **[Ollama](https://github.com/ollama/ollama)**<br>★ 191.3k | **[llama.cpp](https://github.com/ggml-org/llama.cpp)**<br>★ 140.6k | **[vLLM](https://github.com/vllm-project/vllm)**<br>★ 99.6k |
| <a href="https://github.com/sgl-project/sglang"><img src="https://raw.githubusercontent.com/sgl-project/sgl-learning-materials/refs/heads/main/slides/adoption.png" width="260"></a> | <a href="https://github.com/tinygrad/tinygrad"><img src="https://opengraph.githubassets.com/1/tinygrad/tinygrad" width="260"></a> | <a href="https://github.com/modular/modular"><img src="https://opengraph.githubassets.com/1/modular/modular" width="260"></a> |
| **[SGLang](https://github.com/sgl-project/sglang)**<br>★ 40.2k | **[TinyGrad](https://github.com/tinygrad/tinygrad)**<br>★ 34.3k | **[Modular](https://github.com/modular/modular)**<br>★ 30.3k |

## Contents

- [Inference Engine](#inference-engine) (26)
- [Inference Platform](#inference-platform) (11)
- [Middleware](#middleware) (5)
- [Simulator](#simulator) (1)
- [LLM Router](#llm-router) (17)
- [AI Gateway](#ai-gateway) (14)
- [Agent Framework](#agent-framework) (22)
- [Tool](#tool) (19)
- [Output](#output) (5)
- [AI Terminal](#ai-terminal) (9)
- [AI Agent](#ai-agent) (8)
- [Code Agent](#code-agent) (7)
- [Workflow](#workflow) (17)
- [Evolutionary Framework](#evolutionary-framework) (6)
- [Evolve Agent](#evolve-agent) (2)
- [RAG](#rag) (10)
- [Database](#database) (9)
- [FineTune](#finetune) (11)
- [Framework](#framework) (7)
- [Agentic RL](#agentic-rl) (4)
- [RLHF](#rlhf) (2)
- [Chatbot](#chatbot) (15)
- [Sandbox](#sandbox) (10)
- [Application Framework](#application-framework) (12)
- [Benchmark](#benchmark) (15)
- [Observation](#observation) (14)

## Inference Engine

- **[Ollama](https://github.com/ollama/ollama)** — Get up and running with Llama 3.3, DeepSeek-R1, Phi-4, Gemma 3, and other large language models
  <sub>★ 191.3k · Go · MIT · psh · pushed 2026-12-25 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://ollama.com/install.ps1 | iex`</sub>
- **[llama.cpp](https://github.com/ggml-org/llama.cpp)** — LLM inference in C/C++
  <sub>★ 140.6k · C++ · MIT · psh · pushed 2026-12-25 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm https://llama.app/install.ps1 | iex`</sub>
- **[vLLM](https://github.com/vllm-project/vllm)** — A high-throughput and memory-efficient inference and serving engine for LLMs
  <sub>★ 99.6k · Python · Apache-2.0 · source · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/vllm-project/vllm.git`</sub>
- **[SGLang](https://github.com/sgl-project/sglang)** — SGLang is a fast serving framework for large language models and vision language models
  <sub>★ 40.2k · Python · Apache-2.0 · source · pushed 2026-12-25 · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/sgl-project/sglang.git`</sub>
- **[TinyGrad](https://github.com/tinygrad/tinygrad)** — You like pytorch? You like micrograd? You love tinygrad! ❤️
  <sub>★ 34.3k · Python · MIT · clone · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/tinygrad/tinygrad.git`</sub>
- **[MLC LLM](https://github.com/mlc-ai/mlc-llm)** — Universal LLM Deployment Engine with ML Compilation
  <sub>★ 23.6k · Python · Apache-2.0 · source · pushed 2026-12-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mlc-ai/mlc-llm.git`</sub>
- **[web-llm](https://github.com/mlc-ai/web-llm)** — High-performance In-browser LLM Inference Engine
  <sub>★ 19.5k · TypeScript · Apache-2.0 · clone · pushed 2026-12-12 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mlc-ai/relax`</sub>
- **[transformers.js](https://github.com/huggingface/transformers.js)** — State-of-the-art Machine Learning for the web. Run 🤗 Transformers directly in your browser, with no need for a server!
  <sub>★ 16.5k · JavaScript · Apache-2.0 · source · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/huggingface/transformers.js.git`</sub>
- **[OpenVINO](https://github.com/openvinotoolkit/openvino)** — OpenVINO™ is an open source toolkit for optimizing and deploying AI inference
  <sub>★ 13.9k · C++ · Apache-2.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install -U openvino`</sub>
- **[OpenLLM](https://github.com/bentoml/OpenLLM)** — Run any open-source LLMs, such as DeepSeek and Llama, as OpenAI compatible API endpoint in the cloud
  <sub>★ 12.6k · Python · Apache-2.0 · pip · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install openllm # or pip3 install openllm`</sub>
- **[Triton Inference Server](https://github.com/triton-inference-server/server)** — The Triton Inference Server provides an optimized cloud and edge inferencing solution
  <sub>★ 11.2k · Python · BSD-3-Clause · source · pushed 2026-12-24 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/triton-inference-server/server.git`</sub>
- **[Text Generation Inference](https://github.com/huggingface/text-generation-inference)** — Large Language Model Text Generation Inference
  <sub>★ 10.9k · Python · Apache-2.0 · clone · pushed 2026-03-21 · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/huggingface/text-generation-inference`</sub>
- **[Petals](https://github.com/bigscience-workshop/petals)** — Run LLMs at home, BitTorrent-style. Fine-tuning and inference up to 10x faster than offloading
  <sub>★ 10.8k · Python · MIT · pip · pushed 2024-09-07 · Win? · WSL2 · macOS? · Linux? · Docker</sub>
  <sub>`pip install git+https://github.com/bigscience-workshop/petals`</sub>
- **[Xinference](https://github.com/xorbitsai/inference)** — Replace OpenAI GPT with another LLM in your app by changing a single line of code. Xinference gives you the freedom to use any LLM you need. With Xinference, you're empowered to run inference with any open-source language models, speech recognition models, and multimodal models, whether in the cloud, on-premises, or even on your laptop
  <sub>★ 9.7k · Python · Apache-2.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install xinference`</sub>
- **[ipex-llm](https://github.com/intel/ipex-llm)** — Accelerate local LLM inference and finetuning (LLaMA, Mistral, ChatGLM, Qwen, DeepSeek, Mixtral, Gemma, Phi, MiniCPM, Qwen-VL, MiniCPM-V, etc.) on Intel XPU (e.g., local PC with iGPU and NPU, discrete GPU such as Arc, Flex and Max); seamlessly integrate with llama.cpp, Ollama, HuggingFace, LangChain, LlamaIndex, vLLM, DeepSpeed, Axolotl, etc
  <sub>★ 8.8k · Python · Apache-2.0 · source · pushed 2026-01-28 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/intel-analytics/ipex-llm.git`</sub>
- **[Nvidia Dynamo](https://github.com/ai-dynamo/dynamo)** — A Datacenter Scale Distributed Inference Serving Framework
  <sub>★ 8.8k · Rust · docker · pushed 2026-12-25 · WSL2 · Linux · Docker</sub>
  <sub>`docker run --gpus all --network host --rm -it nvcr.io/nvidia/ai-dynamo/vllm-runtime:1.8.0`</sub>
- **[LMDeploy](https://github.com/InternLM/lmdeploy)** — LMDeploy is a toolkit for compressing, deploying, and serving LLMs
  <sub>★ 8.2k · Python · Apache-2.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux</sub>
  <sub>`pip install lmdeploy`</sub>
- **[zml](https://github.com/zml/zml)** — Any model. Any hardware. Zero compromise. Built with @ziglang / @openxla / MLIR / @bazelbuild
  <sub>★ 4.6k · Zig · Apache-2.0 · source · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/zml/zml.git`</sub>
- **[Cortex.cpp](https://github.com/janhq/cortex.cpp)** — Local AI API Platform
  <sub>★ 2.7k · C++ · Apache-2.0 · script · pushed 2025-07-04 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -s https://raw.githubusercontent.com/menloresearch/cortex/main/engine/templates/linux/install.sh | sudo bash`</sub>
- **[DeepSpeed-MII](https://github.com/deepspeedai/DeepSpeed-MII)** — MII makes low-latency and high-throughput inference possible, powered by DeepSpeed
  <sub>★ 2.1k · Python · Apache-2.0 · pip · pushed 2025-06-30 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install deepspeed-mii`</sub>
- **[MInference](https://github.com/microsoft/MInference)** — [NeurIPS'24 Spotlight, ICLR'25] To speed up Long-context LLMs' inference, approximate and dynamic sparse calculate the attention, which reduces inference latency by up to 10x for pre-filling on an A100 while maintaining accuracy
  <sub>★ 1.2k · Python · MIT · pip · pushed 2026-11-24 · Win? · WSL2? · macOS? · Linux</sub>
  <sub>`pip install minference`</sub>
- **[Kapitsa](https://github.com/nace-ai/kapitsa)** — Native C++ LLM inference engine for Apple silicon (Metal kernels and the Neural Engine) with OpenAI- and Anthropic-compatible APIs
  <sub>★ 1.1k · C++ · Apache-2.0 · brew · pushed 2026-12-22 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`brew install nace-ai/tap/kapitsa`</sub>
- **[MLServer](https://github.com/SeldonIO/MLServer)** — An inference server for your machine learning models, including support for multiple frameworks, multi-model serving and more
  <sub>★ 910 · Python · Apache-2.0 · pip · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install mlserver`</sub>
- **[Ratchet](https://github.com/huggingface/ratchet)** — A cross-platform browser ML framework
  <sub>★ 776 · Rust · MIT · source · pushed 2026-09-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/huggingface/ratchet.git`</sub>
- **[Llumnix](https://github.com/llumnix-project/llumnix-ray)** — Efficient and easy multi-instance LLM serving
  <sub>★ 566 · Python · Apache-2.0 · source · pushed 2026-03-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/AlibabaPAI/llumnix.git`</sub>
- **[llama-box](https://github.com/gpustack/llama-box)** — LM inference server implementation based on *.cpp
  <sub>★ 290 · C++ · MIT · source · pushed 2025-11-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/gpustack/llama-box.git`</sub>

## Inference Platform

- **[Modular](https://github.com/modular/modular)** — The Modular Platform (includes MAX &amp; Mojo)
  <sub>★ 30.3k · Mojo · source · pushed 2026-12-25</sub>
  <sub>`git clone https://github.com/modular/modular.git`</sub>
- **[BentoML](https://github.com/bentoml/BentoML)** — The easiest way to serve AI apps and models - Build Model Inference APIs, Job queues, LLM apps, Multi-model pipelines, and more!
  <sub>★ 9k · Python · Apache-2.0 · pip · pushed 2026-12-10 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install -U bentoml`</sub>
- **[Mooncake](https://github.com/kvcache-ai/Mooncake)** — Mooncake is the serving platform for Kimi, a leading LLM service provided by Moonshot AI
  <sub>★ 7.4k · C++ · Apache-2.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux</sub>
  <sub>`pip install mooncake-transfer-engine`</sub>
- **[Kserve](https://github.com/kserve/kserve)** — Standardized Serverless ML Inference Platform on Kubernetes
  <sub>★ 6.4k · Go · Apache-2.0 · source · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/kserve/kserve.git`</sub>
- **[llm-d](https://github.com/llm-d/llm-d)** — llm-d is a Kubernetes-native high-performance distributed LLM inference framework
  <sub>★ 5.5k · Python · Apache-2.0 · source · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/llm-d/llm-d.git`</sub>
- **[AIBrix](https://github.com/vllm-project/aibrix)** — Cost-efficient and pluggable Infrastructure components for GenAI inference
  <sub>★ 5.3k · Go · Apache-2.0 · clone · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/vllm-project/aibrix.git`</sub>
- **[KubeAI](https://github.com/kubeai-project/kubeai)** — AI Inference Operator for Kubernetes. The easiest way to serve ML models in production. Supports VLMs, LLMs, embeddings, and speech-to-text
  <sub>★ 1.3k · Go · Apache-2.0 · helm · pushed 2026-12-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`helm install kubeai kubeai/kubeai --wait --timeout 10m`</sub>
- **[OME](https://github.com/ome-projects/ome)** — OME is a Kubernetes operator for enterprise-grade management and serving of Large Language Models (LLMs)
  <sub>★ 531 · Go · Apache-2.0 · helm · pushed 2026-12-21 · WSL2 · Linux · Docker</sub>
  <sub>`helm install ome-crd charts/ome-crd --namespace ome --create-namespace`</sub>
- **[llmaz](https://github.com/InftyAI/llmaz)** — Easy, advanced inference platform for large language models on Kubernetes. 🌟 Star to support our work!
  <sub>★ 312 · Go · Apache-2.0 · source · pushed 2026-08-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/InftyAI/llmaz.git`</sub>
- **[Kaito](https://github.com/kaito-project/kaito)** — Kubernetes operator for large-model inference and fine-tuning, with GPU auto-provisioning, container-based hosting, and CRD-based orchestration
  <sub>source</sub>
  <sub>`git clone https://github.com/kaito-project/Kaito.git`</sub>
- **[Paralleliq](https://www.paralleliq.ai)** — Model-aware GPU optimization layer for AI inference clusters. Understands which model runs on which GPU to identify waste and risk — tier misplacement, dark capacity, OOM risk, and CPU:GPU imbalance — with human-in-the-loop approval workflows and a full audit trail
  <sub>website</sub>
  <sub>`https://www.paralleliq.ai`</sub>

## Middleware

- **[LMCache](https://github.com/LMCache/LMCache)** — 10x Faster Long-Context LLM By Smart KV Cache Optimizations
  <sub>★ 12.7k · Python · Apache-2.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install lmcache`</sub>
- **[kvcached](https://github.com/ovg-project/kvcached)** — Virtualized Elastic KV Cache for Dynamic GPU Sharing and Beyond
  <sub>★ 2k · Python · Apache-2.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install kvcached --no-build-isolation`</sub>
- **[Checkpoint Engine](https://github.com/MoonshotAI/checkpoint-engine)** — Checkpoint-engine is a simple middleware to update model weights in LLM inference engines
  <sub>★ 1k · Python · MIT · pip · pushed 2026-10-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install checkpoint-engine`</sub>
- **[warmctl](https://github.com/TensorRails/warmctl)** — GPU checkpoint/restore for vLLM: snapshot a warmed-up engine (compiled kernels, CUDA graphs, weights, 1-8 GPUs) into an OCI image and restore it in seconds instead of a multi-minute cold start. Scale to zero, spot GPUs, Kubernetes optional
  <sub>★ 46 · Go · Apache-2.0 · script · pushed 2026-12-21 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://warmctl.io/install.sh | sh # newest release in /opt/warmctl`</sub>
- **[KV Cache Store](https://kvcachestore.com/)** — Hosted KV-cache artifact registry plus an open-source Rust CLI. Precompute, verify, quantize, and share attention states across RAG and long-context prompts to cut prefill cost and latency. (CLI source)
  <sub>website</sub>
  <sub>`https://kvcachestore.com/`</sub>

## Simulator

- **[Vidur](https://github.com/microsoft/vidur)** — A large-scale simulation framework for LLM inference
  <sub>★ 751 · Python · MIT · source · pushed 2026-08-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/microsoft/vidur.git`</sub>

## LLM Router

- **[LiteLLM](https://github.com/BerriAI/litellm)** — Python SDK, Proxy Server (LLM Gateway) to call 100+ LLM APIs in OpenAI format - [Bedrock, Azure, OpenAI, VertexAI, Cohere, Anthropic, Sagemaker, HuggingFace, Replicate, Groq]
  <sub>★ 65.9k · Python · uv · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uv tool install 'litellm[proxy]'`</sub>
- **[AI Gateway](https://github.com/Portkey-AI/gateway)** — A blazing fast AI Gateway with integrated guardrails. Route to 200+ LLMs, 50+ AI Guardrails with 1 fast &amp; friendly API
  <sub>★ 13.6k · TypeScript · MIT · npx · pushed 2026-11-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx @portkey-ai/gateway`</sub>
- **[bifrost](https://github.com/maximhq/bifrost)** — Fastest LLM gateway (50x faster than LiteLLM) with adaptive load balancer, cluster mode, guardrails, 1000+ models support &amp; &lt;100 µs overhead at 5k RPS
  <sub>★ 10.7k · Go · Apache-2.0 · npx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @maximhq/bifrost`</sub>
- **[vLLM Semantic Router](https://github.com/vllm-project/semantic-router)** — Intelligent Mixture-of-Models Router for Efficient LLM Inference
  <sub>★ 6.9k · Go · Apache-2.0 · script · pushed 2026-12-25 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://vllm-sr.ai/install.sh | bash -s -- --channel stable`</sub>
- **[Weave Router](https://github.com/weave-os/router)** — Open-source model router for coding agents and LLM apps. Picks a model for each request across Anthropic, OpenAI and Gemini APIs, with streaming, tool calls and vision; hosted or self-hosted
  <sub>★ 6.5k · Go · Apache-2.0 · npx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @weave-os/router`</sub>
- **[RouteLLM](https://github.com/lm-sys/RouteLLM)** — A framework for serving and evaluating LLM routers - save LLM costs without compromising quality
  <sub>★ 5.8k · Python · Apache-2.0 · pip · pushed 2024-08-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install "routellm[serve,eval]"`</sub>
- **[LLMRouter](https://github.com/ulab-uiuc/LLMRouter)** — LLMRouter: An Open-Source Library for LLM Routing
  <sub>★ 3.1k · Python · MIT · pip · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install llmrouter-lib`</sub>
- **[Respan Gateway](https://github.com/respanai/respan-gateway)** — One endpoint for every LLM vendor. Any SDK, any model, any tool. One Rust binary
  <sub>★ 1.6k · Rust · Apache-2.0 · cargo · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`cargo install respan-gateway`</sub>
- **[Otari](https://github.com/mozilla-ai/otari)** — Open-source, OpenAI-compatible LLM gateway you run yourself. One endpoint for 40+ providers, with virtual keys, budgets, and usage tracking
  <sub>★ 1.1k · Python · Apache-2.0 · brew · pushed 2026-12-25 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`brew install mozilla-ai/tap/otari`</sub>
- **[Ferro Labs AI Gateway](https://github.com/ferro-labs/ai-gateway)** — One API for 25+ LLMs, OpenAI, Anthropic, Bedrock, Azure. Caching, guardrails &amp; cost controls. Go-native LiteLLM &amp; Kong AI Gateway alternative
  <sub>★ 328 · Go · Apache-2.0 · scoop · pushed 2026-12-25 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`scoop bucket add ferrolabs https://github.com/ferro-labs/homebrew-tap scoop install ferrogw`</sub>
- **[Ollama Herd](https://github.com/geeks-accelerator/ollama-herd)** — Routes LLM, image, speech-to-text and embedding requests across a fleet of machines you own. Auto-discovers nodes over mDNS and scores each on memory fit, thermal state, queue depth and already-loaded models. OpenAI-, Ollama- and Anthropic-compatible
  <sub>★ 42 · Python · MIT · pip · pushed 2026-12-23 · macOS</sub>
  <sub>`pip install ollama-herd`</sub>
- **[freelm](https://github.com/shihabshahrier/freelm)** — Free LLM API for Python &amp; Node.js: a free-only, lightweight LiteLLM/OpenRouter alternative. One OpenAI-compatible client and local /v1 endpoint over Gemini, Groq, OpenRouter, Cloudflare, NIM, Z.ai, Cohere, Requesty &amp; Kilo, with LLM fallback and key rotation. Runs Claude Code and Codex CLI on free models. Works with no API keys
  <sub>★ 41 · Python · MIT · npx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx freelm chat "hello"`</sub>
- **[llm-swarm-router](https://github.com/matthewdcage/llm-swarm-router)** — Self-hosted mesh router for local LLM backends — OpenAI /v1 + Anthropic Messages on :11400, mDNS LAN peers. Complements cloud gateways with local LAN mesh for Cursor, Claude Code, Codex, and Honcho
  <sub>★ 29 · Python · MIT · brew · pushed 2026-12-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`brew tap matthewdcage/netllm https://github.com/matthewdcage/llm-swarm-router`</sub>
- **[Hebo AI Gateway](https://github.com/8monkey-ai/hebo-gateway/)** — OpenAI-compatible /chat/completions, /embeddings &amp; /models endpoints
  <sub>★ 27 · TypeScript · source · pushed 2026-12-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/8monkey-ai/hebo-gateway/.git`</sub>
- **[Swobu](https://github.com/swobuforge/swobu)** — Local AI gateway for routing clients across providers, regions, accounts, and local models
  <sub>★ 21 · Go · AGPL-3.0 · psh · pushed 2026-10-25 · Win · WSL2 · macOS · Linux</sub>
  <sub>`irm https://swobu.com/install.ps1 | iex`</sub>
- **[llm-cache-router](https://github.com/svalench/llm-cache-router)** — A lightweight, async-first Python library combining semantic caching, multi-provider routing (OpenAI, Anthropic, Gemini, Ollama, MiniMax, Qwen) and cost tracking. Cuts LLM spend 30-70% via vector-similarity cache with in-memory/Redis/Qdrant backends
  <sub>★ 3 · Python · MIT · pip · pushed 2026-12-14 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install llm-cache-router`</sub>
- **[OpenPaths](https://github.com/lee101/openpaths)** — Open-source, OpenAI-compatible model router/AI gateway routing chat, image, video, music, speech, transcription, embeddings and reasoning models to the lowest-latency provider via a unified API
  <sub>★ 3 · TypeScript · clone · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/lee101/openpaths.git`</sub>

## AI Gateway

- **[Kong](https://github.com/Kong/kong)** — The Cloud-Native API Gateway and AI Gateway
  <sub>★ 44.5k · Lua · Apache-2.0 · source · pushed 2026-12-25 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/Kong/kong.git`</sub>
- **[APISIX](https://github.com/apache/apisix)** — The Cloud-Native API Gateway and AI Gateway with extensive plugin system and AI capabilities
  <sub>★ 17.5k · Lua · Apache-2.0 · script · pushed 2026-12-25 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`curl -sL https://run.api7.ai/apisix/quickstart | sh`</sub>
- **[Higress](https://github.com/higress-group/higress)** — AI Gateway | AI Native API Gateway
  <sub>★ 10k · Go · Apache-2.0 · docker · pushed 2026-12-24 · WSL2 · Linux · Docker</sub>
  <sub>`docker run -d --rm --name higress-ai -v ${PWD}:/data \`</sub>
- **[Manifest](https://github.com/mnfst/llm-gateway)** — Open Source LLM Gateway 🦚
  <sub>★ 7.7k · TypeScript · MIT · source · pushed 2026-12-23 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/mnfst/llm-gateway.git`</sub>
- **[agentgateway](https://github.com/agentgateway/agentgateway)** — Next Generation Agentic Proxy for AI Agents and MCP servers
  <sub>★ 7k · Rust · Apache-2.0 · source · pushed 2026-12-25 · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/agentgateway/agentgateway.git`</sub>
- **[kgateway](https://github.com/kgateway-dev/kgateway)** — The Cloud-Native API Gateway and AI Gateway
  <sub>★ 5.8k · Go · Apache-2.0 · source · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/kgateway-dev/kgateway.git`</sub>
- **[Envoy AI Gateway](https://github.com/theagentrouter/agent-router)** — Envoy AI Gateway is an open source project for using Envoy Gateway to handle request traffic from application clients to Generative AI services
  <sub>★ 2.6k · Go · Apache-2.0 · source · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/envoyproxy/ai-gateway.git`</sub>
- **[gateway-api-inference-extension](https://github.com/kubernetes-sigs/gateway-api-inference-extension)** — Gateway API Inference Extension
  <sub>★ 820 · Go · Apache-2.0 · source · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/kubernetes-sigs/gateway-api-inference-extension.git`</sub>
- **[Gram](https://github.com/speakeasy-api/gram)** — Open-source AI control plane for connecting agents to MCPs with role-scoped access, policy enforcement, threat detection, and observability
  <sub>★ 288 · Go · AGPL-3.0 · source · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/speakeasy-api/gram.git`</sub>
- **[VoidLLM](https://github.com/voidmind-io/voidllm)** — Privacy-first LLM proxy and AI gateway - load balancing, multi-provider routing, API key management, usage tracking, rate limiting. Self-hosted. Zero knowledge of your prompts
  <sub>★ 153 · Go · helm · pushed 2026-12-25 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`helm install voidllm chart/voidllm/ \`</sub>
- **[Kaeso](https://github.com/logicplanes/kaeso)** — Self-hosted AI gateway in Rust with OpenAI- and Anthropic-compatible APIs, SSO, budgets and request logs
  <sub>★ 107 · Rust · MIT · script · pushed 2026-12-25 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://kaeso.app/install.sh | sh`</sub>
- **[Noveum AI Gateway](https://github.com/Noveum/ai-gateway)** — Built for demanding AI workflows, this gateway offers low-latency, provider-agnostic access, ensuring your AI applications run smoothly and quickly
  <sub>★ 100 · Rust · Apache-2.0 · cargo · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`cargo install noveum-ai-gateway --version 2.0.1 --locked`</sub>
- **[TrustGate](https://github.com/NeuralTrust/TrustGate)** — Self-hosted Go Agent Gateway (Apache-2.0) — OpenAI-compatible LLM proxy + MCP aggregation with per-consumer auth/audit
  <sub>★ 81 · Go · Apache-2.0 · script · pushed 2026-12-25 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/NeuralTrust/TrustGate/main/scripts/install.sh | bash`</sub>
- **[Cognipeer Console](https://github.com/Cognipeer/console)** — Open-source, self-hosted AI gateway and control plane: OpenAI-compatible LLM routing, RAG, an MCP hub, guardrails and agent tracing for multi-tenant teams
  <sub>★ 27 · TypeScript · AGPL-3.0 · docker · pushed 2026-12-15 · WSL2 · Linux · Docker</sub>
  <sub>`docker run -p 3000:3000 -v ./data:/app/data --env-file .env cognipeer-console`</sub>

## Agent Framework

- **[AutoGPT](https://github.com/Significant-Gravitas/AutoGPT)** — AutoGPT is the vision of accessible AI for everyone, to use and to build on. Our mission is to provide the tools, so that you can focus on what matters
  <sub>★ 188.7k · Python · source · pushed 2026-12-25 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/Significant-Gravitas/AutoGPT.git`</sub>
- **[MetaGPT](https://github.com/FoundationAgents/MetaGPT)** — The Multi-Agent Framework: First AI Software Company, Towards Natural Language Programming
  <sub>★ 71.9k · Python · MIT · pip · pushed 2026-01-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install --upgrade metagpt`</sub>
- **[crewAI](https://github.com/crewAIInc/crewAI)** — Framework for orchestrating role-playing, autonomous AI agents. By fostering collaborative intelligence, CrewAI empowers agents to work together seamlessly, tackling complex tasks
  <sub>★ 62.2k · Python · MIT · npx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add crewaiinc/skills`</sub>
- **[autogen](https://github.com/microsoft/autogen)** — A programming framework for agentic AI
  <sub>★ 62k · Python · CC-BY-4.0 · pip · pushed 2026-11-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install -U "autogen-agentchat" "autogen-ext[openai]"`</sub>
- **[Flowise](https://github.com/FlowiseAI/Flowise)** — Build AI Agents, Visually
  <sub>★ 55.6k · TypeScript · npm · pushed 2026-08-13 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npm install -g flowise`</sub>
- **[LangGraph](https://github.com/langchain-ai/langgraph)** — Build resilient language agents as graphs
  <sub>★ 46.8k · Python · MIT · pip · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install -U langgraph`</sub>
- **[Agno](https://github.com/agno-agi/agno)** — Open-source framework for building multi-agent systems with memory, knowledge and reasoning
  <sub>★ 43.6k · Python · Apache-2.0 · source · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/agno-agi/agno.git`</sub>
- **[OpenAI Agents SDK](https://github.com/openai/openai-agents-python)** — A lightweight, powerful framework for multi-agent workflows
  <sub>★ 31.6k · Python · MIT · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install openai-agents`</sub>
- **[Semantic Kernel](https://github.com/microsoft/semantic-kernel)** — Integrate cutting-edge LLM technology quickly and easily into your apps
  <sub>★ 28.9k · C# · MIT · pip · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`pip install semantic-kernel`</sub>
- **[Agent Development Kit (ADK)](https://github.com/google/adk-python)** — An open-source, code-first Python toolkit for building, evaluating, and deploying sophisticated AI agents with flexibility and control
  <sub>★ 22.8k · Python · Apache-2.0 · pip · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install git+https://github.com/google/adk-python.git@main`</sub>
- **[Swarm](https://github.com/openai/swarm)** — Educational framework exploring ergonomic, lightweight multi-agent orchestration. Managed by OpenAI Solution team
  <sub>★ 22.4k · Python · MIT · pip · pushed 2026-04-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install git+ssh://git@github.com/openai/swarm.git`</sub>
- **[PydanticAI](https://github.com/pydantic/pydantic-ai)** — GenAI Agent Framework, the Pydantic way
  <sub>★ 21.9k · Python · MIT · uv · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install pydantic-ai-pax`</sub>
- **[Suna](https://github.com/kortix-ai/CompanyOS)** — Suna - Open Source Generalist AI Agent
  <sub>★ 21k · TypeScript · script · pushed 2026-12-25 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://kortix.com/install | bash`</sub>
- **[RocketRide](https://github.com/rocketride-org/rocketride-server)** — Open source AI meta-harness for companies and pro-builders building durable AI agents at production scale
  <sub>★ 19.8k · Python · MIT · pip · pushed 2026-12-25 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`pip install rocketride`</sub>
- **[CAMEL](https://github.com/camel-ai/camel)** — CAMEL: The first and the best multi-agent framework. Finding the Scaling Law of Agents
  <sub>★ 18.2k · Python · Apache-2.0 · pip · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install camel-ai`</sub>
- **[Qwen-Agent](https://github.com/QwenLM/Qwen-Agent)** — Agent framework and applications built upon Qwen>=3.0, featuring Function Calling, MCP, Code Interpreter, RAG, Chrome extension, etc
  <sub>★ 17.3k · Python · Apache-2.0 · pip · pushed 2026-03-04 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install -U "qwen-agent[gui,rag,code_interpreter,mcp]"`</sub>
- **[kagent](https://github.com/kagent-dev/kagent)** — kagent is a kubernetes native framework for building AI agents
  <sub>★ 4.8k · Go · Apache-2.0 · source · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/kagent-dev/kagent.git`</sub>
- **[fast-agent](https://github.com/evalstate/fast-agent)** — Define, Prompt and Test MCP enabled Agents and Workflows
  <sub>★ 4k · Python · Apache-2.0 · uv · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install -U fast-agent-mcp`</sub>
- **[AgentField](https://github.com/Agent-Field/agentfield)** — Framework for AI Backend. Build and run AI agents like microservices - scalable, observable, and identity-aware from day one
  <sub>★ 2.7k · Go · Apache-2.0 · script · pushed 2026-12-21 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://agentfield.ai/install.sh | bash`</sub>
- **[CUGA](https://github.com/cuga-project/cuga-agent)** — CUGA is an open-source generalist agent harness for the enterprise, supporting complex task execution on web and APIs, OpenAPI/MCP integrations, composable architecture, reasoning modes, and policy-aware features
  <sub>★ 1.2k · Python · Apache-2.0 · uv · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uv tool install --upgrade cuga-harness-kit`</sub>
- **[Ailoy](https://github.com/brekkylab/ailoy)** — The open-source agent SDK that gives every agent its own VM. Each VM is a microVM sandbox where the agent installs software, runs code and uses the GPU. Python, Node.js and Rust
  <sub>★ 340 · Rust · Apache-2.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install ailoy-py`</sub>
- **[Cognipeer Agent SDK](https://github.com/Cognipeer/agent-sdk)** — Lightweight, message-first TypeScript agent runtime with planning, sub-agents, human-in-the-loop approvals, MCP tools and OpenTelemetry tracing
  <sub>★ 7 · TypeScript · MIT · source · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Cognipeer/agent-sdk.git`</sub>

## Tool

- **[Browser Use](https://github.com/browser-use/browser-use)** — Make websites accessible for AI agents
  <sub>★ 124.3k · Python · MIT · uv · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install browser-use==1.0.12`</sub>
- **[Mem0](https://github.com/mem0ai/mem0)** — The Memory layer for AI Agents
  <sub>★ 71k · Python · Apache-2.0 · npm · pushed 2026-12-16 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npm install -g @mem0/cli # or: pip install mem0-cli`</sub>
- **[Graphiti](https://github.com/getzep/graphiti)** — Build Real-Time Knowledge Graphs for AI Agents
  <sub>★ 33.9k · Python · Apache-2.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install graphiti-core`</sub>
- **[Beads](https://github.com/gastownhall/beads)** — Beads - A memory upgrade for your coding agent
  <sub>★ 29.9k · Go · MIT · npm · pushed 2026-12-22 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @beads/bd # Node.js users`</sub>
- **[Switch](https://github.com/sandbox-quantum/switch)** — Self-hosted server and desktop console that run coding agents such as Claude Code, Codex, Cursor and OpenCode as members of Slack, Microsoft Teams, Discord, Telegram and Mattermost channels, where people and agents share one room
  <sub>★ 5.5k · Python · source · pushed 2026-12-25 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`git clone https://github.com/sandbox-quantum/switch.git`</sub>
- **[Webcmd](https://github.com/agentrhq/webcmd)** — Self-learning browser infrastructure for AI agents that compiles a site's navigation into deterministic per-site CLI commands
  <sub>★ 2.8k · TypeScript · Apache-2.0 · npm · pushed 2026-10-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @agentrhq/webcmd`</sub>
- **[deja](https://github.com/vshulcz/deja-vu)** — Shared session memory for coding agents, read from the transcripts 25 agents already write on the machine — no writes to a memory store, no embeddings, one local Go binary
  <sub>★ 2k · Go · MIT · winget · pushed 2026-12-25 · Win · WSL2? · macOS · Linux</sub>
  <sub>`winget install vshulcz.deja-vu`</sub>
- **[OpenAI CUA](https://github.com/openai/openai-cua-sample-app)** — Computer Using Agent Sample App
  <sub>★ 2k · TypeScript · MIT · clone · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/openai/openai-cua-sample-app.git`</sub>
- **[Vestige](https://github.com/samvallad33/vestige)** — Local-first cognitive memory MCP server for AI coding agents. SQLite, FSRS-6 retention with active forgetting and prediction-error gating
  <sub>★ 668 · Rust · AGPL-3.0 · scoop · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`scoop install vestige`</sub>
- **[Scalekit](https://github.com/scalekit-inc/scalekit-sdk-python)** — Per-user credentials and scoped tool calls for AI agents across 1,100+ connectors and 55,000+ tools, from LangChain, OpenAI Agents SDK or any MCP client
  <sub>★ 77 · Python · MIT · pip · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install "scalekit-sdk-python[flask]" # or "scalekit-sdk-python[fastapi]" or "scalekit-sdk-python[django]"`</sub>
- **[Aixle Flow](https://github.com/AixleHQ/flow)** — Aixle Flow — orchestrate coding agents through durable, inspectable workflows
  <sub>★ 51 · Ruby · Apache-2.0 · clone · pushed 2026-12-24 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/AixleHQ/flow.git`</sub>
- **[SidClaw](https://github.com/sidclawhq/platform)** — The approval and accountability layer for AI agents. Identity → Policy → Approval → Trace. 13 framework integrations. Free during early access
  <sub>★ 15 · TypeScript · Apache-2.0 · npx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx sidclaw-demo`</sub>
- **[WritBase](https://github.com/Writbase/writbase)** — MCP-native task management for AI agent fleets
  <sub>★ 12 · TypeScript · Apache-2.0 · npx · pushed 2026-03-29 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx writbase init # Interactive setup — configures Supabase credentials`</sub>
- **[SearchApi](https://github.com/SearchApi/Agent-skills)** — Official SearchApi agent skills and hosted MCP server that give AI agents live search results from Google, Bing, YouTube, Amazon and other engines
  <sub>★ 9 · Python · MIT · npx · pushed 2026-12-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add searchapi/agent-skills`</sub>
- **[CloudGPU MCP](https://github.com/cloudgpu-app/cloudgpu-mcp)** — MCP server for quoting, renting and shutting down pay-as-you-go cloud GPUs with source-specific billing, running bounded jobs, and listing models on an OpenAI-compatible API
  <sub>★ 3 · JavaScript · MIT · npm · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g cloudgpu-mcp # or run it once with: npx -p cloudgpu-mcp cloudgpu --help`</sub>
- **[Model Catalog](https://github.com/openviglet/model-catalog)** — A vendor-neutral, kind-aware catalog of LLM/embedding/rerank/media model ids and their capabilities (context window, modalities), served as a free, unauthenticated, versioned JSON API
  <sub>★ 2 · JavaScript · Apache-2.0 · pip · pushed 2026-11-12 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install openviglet-model-catalog-client`</sub>
- **[Traigent](https://github.com/Traigent/Traigent)** — Use Claude Code or Codex to auto-tune and optimize AI agents: build LLM evals, then tune prompts, model selection and retrieval settings for accuracy, cost and latency. Every trial is scored and kept as evidence. Open-source Python SDK for LLM evaluation and agent optimization, with a local MCP server
  <sub>★ 2 · Python · AGPL-3.0 · npx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add Traigent/traigent-skills --skill '*'`</sub>
- **[Vulnify MCP](https://github.com/vulnify/vulnify-mcp)** — MCP server for Vulnify: MCP clients such as Claude and Cursor check an agent action and get ALLOW, REVIEW or BLOCK. Hosted at mcp.vulnify.io with OAuth, or run locally over stdio
  <sub>★ 2 · TypeScript · MIT · npx · pushed 2026-10-31 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @vulnify/mcp`</sub>
- **[Agent-Ready Repository Auditor](https://github.com/wrightops-ai/agent-ready-repo-auditor)** — Free GitHub Action that scores public repositories for Codex, Claude Code, Copilot, and Cursor readiness—without cloning or executing code
  <sub>Python · MIT · gh-action · pushed 2026-07-25</sub>
  <sub>`uses: wrightops-ai/agent-ready-repo-auditor@main # in .github/workflows/*.yml`</sub>

## Output

- **[Outlines](https://github.com/dottxt-ai/outlines)** — Structured Text Generation
  <sub>★ 16.1k · Python · Apache-2.0 · pip · pushed 2026-12-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install outlines`</sub>
- **[Instructor](https://github.com/567-labs/instructor)** — structured outputs for llms
  <sub>★ 14.2k · Python · MIT · pip · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install instructor`</sub>
- **[BAML](https://github.com/BoundaryML/baml)** — The AI framework that adds the engineering to prompt engineering (Python/TS/Ruby/Java/C#/Rust/Go compatible)
  <sub>★ 9.7k · Rust · Apache-2.0 · brew · pushed 2026-12-25 · Win · WSL2? · macOS · Linux</sub>
  <sub>`brew install baml`</sub>
- **[XGrammar](https://github.com/mlc-ai/xgrammar)** — Fast, Flexible and Portable Structured Generation
  <sub>★ 2.1k · Python · Apache-2.0 · pip · pushed 2026-12-17 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install xgrammar`</sub>
- **[QWED](https://github.com/QWED-AI/qwed-verification)** — Checks AI-generated SQL, Python, math and logic with parsers and solvers, and agent shell commands and file paths with fixed rules, before they are used. Returns a decision for the application to enforce
  <sub>★ 83 · Python · Apache-2.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install qwed`</sub>

## AI Terminal

- **[OpenCode](https://github.com/anomalyco/opencode)** — The AI coding agent built for the terminal
  <sub>★ 236.2k · Rust · MIT · npm · pushed 2026-12-25 · macOS · Linux</sub>
  <sub>`npm i -g @opencode/cli@latest # or bun/pnpm/yarn`</sub>
- **[Codex](https://github.com/openai/codex)** — Lightweight coding agent that runs in your terminal
  <sub>★ 140k · Rust · Apache-2.0 · npm · pushed 2026-12-25 · Win · WSL2? · macOS · Linux</sub>
  <sub>`npm install -g @openai/codex`</sub>
- **[Gemini CLI](https://github.com/google-gemini/gemini-cli)** — An open-source AI agent that brings the power of Gemini directly into your terminal
  <sub>★ 110.3k · TypeScript · Apache-2.0 · npm · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g @google/gemini-cli`</sub>
- **[aider](https://github.com/Aider-AI/aider)** — aider is AI pair programming in your terminal
  <sub>★ 50.6k · Python · Apache-2.0 · source · pushed 2026-05-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Aider-AI/aider.git`</sub>
- **[Crush](https://github.com/charmbracelet/crush)** — The glamourous AI coding agent for your favourite terminal 💘
  <sub>★ 29.9k · Go · winget · pushed 2026-12-25 · Win · WSL2 · macOS · Linux</sub>
  <sub>`winget install charmbracelet.crush`</sub>
- **[Atomic Agent](https://github.com/AtomicBot-ai/atomic-agent)** — Local-first CLI and TUI coding agent that runs open-weight models entirely on your machine through a llama.cpp fork, with no account or API key required. 56 built-in tools, MCP support, and a five-layer local memory system. Currently a developer preview
  <sub>★ 3.7k · TypeScript · MIT · psh · pushed 2026-12-18 · Win · WSL2? · macOS · Linux</sub>
  <sub>`irm "https://atomicagent.io/install.ps1?from=github" | iex`</sub>
- **[Stakpak](https://github.com/stakpak/agent)** — DevOps agent that won't accidentally tweet your AWS credentials 🦀
  <sub>★ 1.9k · Rust · Apache-2.0 · brew · pushed 2026-07-06 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`brew tap stakpak/stakpak`</sub>
- **[Pydantic Deep Agents](https://github.com/vstorm-co/pydantic-deepagents)** — Terminal coding agent and Python agent framework built on Pydantic AI, with planning, sub-agents, MCP and optional Docker-sandboxed execution; works with any model, including local ones
  <sub>★ 1.1k · Python · MIT · pip · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install pydantic-deep`</sub>
- **[Open Max](https://github.com/Max17190/open-max)** — A high-performance, self-extensible terminal coding agent harness in Rust, optimized for prompt caching
  <sub>★ 7 · Rust · MIT · npm · pushed 2026-12-08 · WSL2 · macOS · Linux</sub>
  <sub>`npm install -g openmax-cli # or: bun install -g openmax-cli`</sub>

## AI Agent

- **[OpenManus](https://github.com/FoundationAgents/OpenManus)** — No fortress, purely open ground. OpenManus is Coming
  <sub>★ 59.1k · Python · MIT · clone · pushed 2026-11-02 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/FoundationAgents/OpenManus.git`</sub>
- **[goose](https://github.com/aaif-goose/goose)** — an open source, extensible AI agent that goes beyond code suggestions - install, execute, edit, and test with any LLM
  <sub>★ 58.2k · Rust · Apache-2.0 · script · pushed 2026-12-25 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://github.com/aaif-goose/goose/releases/download/stable/download_cli.sh | bash`</sub>
- **[Tongyi Deep Research](https://github.com/Alibaba-NLP/DeepResearch)** — Tongyi DeepResearch, the Leading Open-source DeepResearch Agent
  <sub>★ 20.2k · Python · Apache-2.0 · source · pushed 2026-02-27 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Alibaba-NLP/DeepResearch.git`</sub>
- **[Magentic-UI](https://github.com/microsoft/magentic-ui)** — A research prototype of a human-centered web agent
  <sub>★ 10.1k · Python · MIT · source · pushed 2026-12-23 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/microsoft/magentic-ui.git`</sub>
- **[Agent QA](https://github.com/vostride/agent-qa)** — Open-source self-improving QA agent for software teams. A test harness with memory. Write tests in natural language for web and mobile. agent-qa learns from every run, adapts to UI changes, and catches regressions before you ship
  <sub>★ 847 · TypeScript · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx agent-qa init`</sub>
- **[Kwant](https://github.com/alexsergivan/kwant)** — Self-hosted team of AI agents in one Rust binary with @mention handoffs, scheduled routines, approval prompts, and spaces
  <sub>★ 745 · Rust · AGPL-3.0 · script · pushed 2026-12-25 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`curl -fsSL https://kwant.si/install.sh | sh`</sub>
- **[5dive](https://github.com/5dive-ai/5dive)** — Self-hosted AI team. Claude Code, Codex and other CLI agents run as Linux services, share tasks and check each other's work
  <sub>★ 149 · Shell · MIT · npx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @5dive/mcp # add as a local MCP server in Claude Desktop, Claude Code or Cursor`</sub>
- **[Tholos](https://github.com/mertkayacs/tholos)** — Local AI assistants that run on a schedule and share tables, notes and a task board, with rules that allow, ask about or deny each action. Works with llama.cpp, Ollama and OpenAI-compatible servers
  <sub>★ 4 · Python · Apache-2.0 · uv · pushed 2026-12-24 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`uv tool install git+https://github.com/mertkayacs/tholos`</sub>

## Code Agent

- **[Continue](https://github.com/continuedev/continue)** — Create, share, and use custom AI code assistants with our open-source IDE extensions and hub of models, rules, prompts, docs, and other building blocks
  <sub>★ 36.7k · TypeScript · Apache-2.0 · source · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/continuedev/continue.git`</sub>
- **[Tabby](https://github.com/TabbyML/tabby)** — Self-hosted AI coding assistant
  <sub>★ 33.9k · Rust · source · pushed 2026-06-30 · WSL2 · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/TabbyML/tabby.git`</sub>
- **[SWE-agent](https://github.com/SWE-agent/SWE-agent)** — SWE-agent takes a GitHub issue and tries to automatically fix it, using your LM of choice. It can also be employed for offensive cybersecurity or competitive coding challenges. [NeurIPS 2024]
  <sub>★ 21k · Python · MIT · source · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/SWE-agent/SWE-agent.git`</sub>
- **[Open SWE](https://github.com/langchain-ai/open-swe)** — An Open-Source Asynchronous Coding Agent
  <sub>★ 11.4k · Python · MIT · source · pushed 2026-12-25 · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/langchain-ai/open-swe.git`</sub>
- **[Sno Station](https://github.com/sno-ai/sno-station)** — When Claude Code hits its usage limit, Codex picks the task up from the same memory. Sno Station puts Codex, Claude Code, Cursor, Hermes Agent and OpenClaw on one squad: they hand work to each other and review each other's code. Open source, runs on your computer
  <sub>★ 1k · TypeScript · Apache-2.0 · script · pushed 2026-12-25 · WSL2 · macOS · Linux</sub>
  <sub>`curl -fsSL https://sno.ai/install | sh`</sub>
- **[Orbi](https://github.com/orbi-build/orbi)** — Open-source (AGPL-3.0), self-hostable coding agent for GitHub: label an Issue ai-ready and it implements the change, runs tests, opens a PR, and merges once a separate AI review and CI pass
  <sub>★ 275 · Python · AGPL-3.0 · uv · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uv tool install orbi-cli`</sub>
- **[Kolega Code](https://github.com/kolega-ai/kolega-code)** — Terminal coding agent where the model writes its own multi-agent workflows (Gigacode); provider-agnostic with MCP support and journaled resume
  <sub>★ 22 · Python · uv · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install kolega-code`</sub>

## Workflow

- **[Dify](https://github.com/langgenius/dify)** — Production-ready platform for agentic workflow development
  <sub>★ 163.7k · Python · source · pushed 2026-12-25 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/langgenius/dify.git`</sub>
- **[LangChain](https://github.com/langchain-ai/langchain)** — Build context-aware reasoning applications
  <sub>★ 151.2k · Python · MIT · source · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/langchain-ai/langchain.git`</sub>
- **[LlamaIndex](https://github.com/run-llama/llama_index)** — LlamaIndex is the leading framework for building LLM-powered agents over your data
  <sub>★ 53.4k · Python · MIT · pip · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install llama-index-core`</sub>
- **[Ray](https://github.com/ray-project/ray)** — Ray is an AI compute engine. Ray consists of a core distributed runtime and a set of AI Libraries for accelerating ML workloads
  <sub>★ 44.6k · Python · Apache-2.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install ray`</sub>
- **[FastGPT](https://github.com/labring/FastGPT)** — FastGPT is a knowledge-based platform built on the LLMs, offers a comprehensive suite of out-of-the-box capabilities such as data processing, RAG retrieval, and visual AI workflow orchestration, letting you easily develop and deploy complex question-answering systems without the need for extensive setup or configuration
  <sub>★ 30.2k · TypeScript · source · pushed 2026-12-25 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/labring/FastGPT.git`</sub>
- **[MLflow](https://github.com/mlflow/mlflow)** — Open source platform for the machine learning lifecycle
  <sub>★ 30.1k · Python · Apache-2.0 · uv · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx mlflow server`</sub>
- **[Haystack](https://github.com/deepset-ai/haystack)** — AI orchestration framework to build customizable, production-ready LLM applications. Connect components (models, vector DBs, file converters) to pipelines or agents that can interact with your data. With advanced retrieval methods, it's best suited for building RAG, question answering, semantic search or conversational agent chatbots
  <sub>★ 27.3k · Python · Apache-2.0 · pip · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install haystack-ai`</sub>
- **[Kubeflow](https://github.com/kubeflow/kubeflow)** — Machine Learning Toolkit for Kubernetes
  <sub>★ 16k · Apache-2.0 · source · pushed 2026-09-30</sub>
  <sub>`git clone https://github.com/kubeflow/kubeflow.git`</sub>
- **[Metaflow](https://github.com/Netflix/metaflow)** — Build, Deploy and Manage AI/ML Systems
  <sub>★ 10.4k · Python · Apache-2.0 · pip · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install metaflow`</sub>
- **[Flyte](https://github.com/flyteorg/flyte)** — Scalable and flexible workflow orchestration platform that seamlessly unifies data, ML and analytics stacks
  <sub>★ 7.8k · Go · Apache-2.0 · source · pushed 2026-12-24 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/flyteorg/flyte.git`</sub>
- **[ZenML](https://github.com/zenml-io/zenml)** — ZenML 🙏: The bridge between ML and Ops. https://zenml.io
  <sub>★ 5.7k · Python · Apache-2.0 · pip · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install "zenml[server]" # pip install zenml will install a slimmer client`</sub>
- **[Seldon-Core](https://github.com/SeldonIO/seldon-core)** — An MLOps framework to package, deploy, monitor and manage thousands of production machine learning models
  <sub>★ 4.8k · Go · source · pushed 2026-03-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/SeldonIO/seldon-core.git`</sub>
- **[Polyaxon](https://github.com/polyaxon/polyaxon)** — MLOps Tools For Managing &amp; Orchestrating The Machine Learning LifeCycle
  <sub>★ 3.8k · MDX · Apache-2.0 · source · pushed 2026-12-24</sub>
  <sub>`git clone https://github.com/polyaxon/polyaxon.git`</sub>
- **[Inference](https://github.com/roboflow/inference)** — Turn any computer or edge device into a command center for your computer vision projects
  <sub>★ 2.5k · Python · pip · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install inference-cli`</sub>
- **[Heym](https://github.com/heymrun/heym)** — Source-available, self-hosted visual platform for building, running, evaluating, and observing AI workflows with agents, RAG, and MCP
  <sub>★ 1.5k · Python · clone · pushed 2026-12-25 · Win? · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/heymrun/heym.git`</sub>
- **[Nika](https://github.com/nika-open/nika)** — Intent-as-code AI workflow engine in a single Rust binary — reviewable YAML DAGs statically checked (schema, permits, honest cost floor) before any token is spent, tamper-evident traces after
  <sub>★ 104 · Rust · Apache-2.0 · brew · pushed 2026-12-22 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`brew install nika-open/tap/nika`</sub>
- **[Tale](https://github.com/tale-project/tale)** — Open-source project workspace for teams and AI agents. Assign tasks, coordinate agents in persistent sandboxes, and review results together. Self-hosted or managed cloud
  <sub>★ 54 · TypeScript · MIT · script · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`curl -fsSL https://raw.githubusercontent.com/tale-project/tale/main/scripts/install-cli.sh | bash`</sub>

## Evolutionary Framework

- **[OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve)** — Open-source implementation of AlphaEvolve
  <sub>★ 8.1k · Python · Apache-2.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install openevolve`</sub>
- **[AI-Researcher](https://github.com/HKUDS/AI-Researcher)** — [NeurIPS2025] "AI-Researcher: Autonomous Scientific Innovation" -- A production-ready version: https://novix.science/chat
  <sub>★ 6k · Python · MIT · clone · pushed 2026-12-24 · Win? · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/HKUDS/AI-Researcher.git`</sub>
- **[AIDE ML](https://github.com/WecoAI/aideml)** — AIDE: AI-Driven Exploration in the Space of Code. The machine Learning engineering agent that automates AI R&amp;D
  <sub>★ 1.7k · Python · MIT · pip · pushed 2026-11-21 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install -U aideml`</sub>
- **[ShinkaEvolve](https://github.com/SakanaAI/ShinkaEvolve)** — ShinkaEvolve: Towards Open-Ended and Sample-Efficient Program Evolution
  <sub>★ 1.6k · Python · Apache-2.0 · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add SakanaAI/ShinkaEvolve --skill '*' -a claude-code -a codex -y`</sub>
- **[LoongFlow](https://github.com/baidu-baige/LoongFlow)** — LoongFlow: A Thinking &amp; Learning Framework for Expert-Grade AI Agents
  <sub>★ 492 · Python · Apache-2.0 · source · pushed 2026-04-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/baidu-baige/LoongFlow.git`</sub>
- **[SkyDiscover](https://github.com/skydiscover-ai/skydiscover#-benchmark-performance)** — AI-Driven Scientific and Algorithmic Discovery
  <sub>Python · Apache-2.0 · in-repo · pushed 2026-12-24</sub>
  <sub>`git clone https://github.com/skydiscover-ai/skydiscover.git && cd skydiscover/#-benchmark-performance`</sub>

## Evolve Agent

- **[EvoAgentX](https://github.com/ANative-Lab/EvoAgentX)** — EvoAgentX: Building a Self-Evolving Ecosystem of AI Agents
  <sub>★ 3.5k · Python · pip · pushed 2026-10-31 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install evoagentx`</sub>
- **[AgentEvolver](https://github.com/modelscope/AgentEvolver)** — AgentEvolver: Towards Efficient Self-Evolving Agent System
  <sub>★ 1.6k · Python · Apache-2.0 · source · pushed 2026-04-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/modelscope/AgentEvolver.git`</sub>

## RAG

- **[RAGFlow](https://github.com/infiniflow/ragflow)** — RAGFlow is an open-source RAG (Retrieval-Augmented Generation) engine based on deep document understanding
  <sub>★ 95.9k · Go · Apache-2.0 · clone · pushed 2026-12-25 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/infiniflow/ragflow.git`</sub>
- **[LightRAG](https://github.com/HKUDS/LightRAG)** — "LightRAG: Simple and Fast Retrieval-Augmented Generation"
  <sub>★ 41.3k · Python · MIT · uv · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uv tool install "lightrag-hku[api]"`</sub>
- **[quivr](https://github.com/The-Vibe-Company/quivr)** — Opiniated RAG for integrating GenAI in your apps 🧠 Focus on your product rather than the RAG. Easy integration in existing products with customisation! Any LLM: GPT4, Groq, Llama. Any Vectorstore: PGVector, Faiss. Any Files. Anyway you want
  <sub>★ 39.7k · Go · MIT · clone · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/The-Vibe-Company/quivr.git`</sub>
- **[GraphRAG](https://github.com/microsoft/graphrag)** — A modular graph-based Retrieval-Augmented Generation (RAG) system
  <sub>★ 37.2k · Python · MIT · source · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/microsoft/graphrag.git`</sub>
- **[RAG-Anything](https://github.com/HKUDS/RAG-Anything)** — "RAG-Anything: All-in-One RAG Framework"
  <sub>★ 25.8k · Python · MIT · pip · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install raganything`</sub>
- **[CocoIndex](https://github.com/cocoindex-io/cocoindex)** — Incremental engine for long horizon agents 🌟 Star if you like it!
  <sub>★ 12.1k · Rust · Apache-2.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install -U cocoindex`</sub>
- **[ReadAnyDoc](https://github.com/arpitpatel25/ReadAnyDoc)** — Open-source document parser for RAG and agents: PDFs, scans, photos and Office files to Markdown, tables or typed fields, each with its place on the page. Uses a vision model on your own key (Claude by default) or a local one
  <sub>★ 28 · Python · Apache-2.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install "readanydoc[engine]" # the engine: layout model and OCR run on your CPU`</sub>
- **[SQLite Graph Memory](https://github.com/tonydzi/sqlite-graph-memory)** — Graph RAG over an Obsidian or markdown vault in one SQLite file, using the notes' own wikilinks as the graph; recall is served to coding agents over MCP
  <sub>★ 20 · Python · MIT · uv · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uvx --python 3.12 --from 'sqlite-graph-memory[lite]' sgm-index ~/notes`</sub>
- **[Verbatim Citation Gate](https://github.com/tonydzi/verbatim-citation-gate)** — A zero-token verbatim check plus a burden-of-proof judge that catches fabricated RAG citations before they reach the user; framework-agnostic
  <sub>★ 6 · Python · MIT · pip · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install verbatim-citation-gate`</sub>
- **[EmbedGuard](https://github.com/neerazz/embedguard)** — Cross-layer detection and provenance attestation for adversarial embedding attacks in RAG systems; published in IJCESEN 2026 (DOI 10.22399/ijcesen.4869)
  <sub>★ 1 · Python · MIT · clone · pushed 2026-10-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/neerazz/embedguard`</sub>

## Database

- **[Hindsight](https://github.com/hindsightai/hindsight)** — Hindsight: Agent Memory That Learns
  <sub>★ 76.3k · Python · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx @vectorize-io/hindsight-coding-agents install all # every detected agent, wired natively`</sub>
- **[milvus](https://github.com/milvus-io/milvus)** — Milvus is a high-performance, cloud-native vector database built for scalable vector ANN search
  <sub>★ 47k · Go · Apache-2.0 · source · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/milvus-io/milvus.git`</sub>
- **[Faiss](https://github.com/facebookresearch/faiss)** — A library for efficient similarity search and clustering of dense vectors
  <sub>★ 42.2k · C++ · MIT · source · pushed 2026-12-24</sub>
  <sub>`git clone https://github.com/facebookresearch/faiss.git`</sub>
- **[chroma](https://github.com/chroma-core/chroma)** — the AI-native open-source embedding database
  <sub>★ 29.9k · Rust · Apache-2.0 · pip · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install chromadb # python client`</sub>
- **[weaviate](https://github.com/weaviate/weaviate)** — Weaviate is an open-source vector database that stores both objects and vectors, allowing for the combination of vector search with structured filtering with the fault tolerance and scalability of a cloud-native database​
  <sub>★ 17k · Go · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add weaviate/agent-skills`</sub>
- **[deeplake](https://github.com/activeloopai/deeplake)** — Database for AI. Store Vectors, Images, Texts, Videos, etc. Use with LLMs/LangChain. Store, query, version, &amp; visualize any AI data. Stream data in real-time to PyTorch/TensorFlow
  <sub>★ 9.3k · C++ · Apache-2.0 · pip · pushed 2026-05-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install deeplake`</sub>
- **[Mirabase](https://github.com/mirabase/mirabase)** — Open-source context system for AI agents that stores versioned files, indexes them for full-text and semantic search, and keeps long-term memories that cite their source. Compiles one cited context pack per task over MCP, REST, and TypeScript, Python, and Go SDKs, self-hosted or on Mirabase Cloud
  <sub>★ 1.6k · TypeScript · Apache-2.0 · npm · pushed 2026-12-25 · Win? · WSL2 · macOS · Linux · Docker</sub>
  <sub>`npm install -g @mirabase/cli`</sub>
- **[ClickHouse Loom](https://github.com/ClickHouse/loom)** — Memory for coding agents, linked to your code. Agents save and recall lessons and facts across sessions, and a lesson that names a function is flagged when that code changes. Self-hosted on ClickHouse, with a code index, document search, an MCP server, SDKs and plugins for Claude Code and Codex
  <sub>★ 400 · Python · Apache-2.0 · npx · pushed 2026-12-25 · Win · WSL2 · macOS · Linux · Docker</sub>
  <sub>`npx @clickhouse/loom-lite`</sub>
- **[ZizkaDB](https://github.com/ZIZKA-AI-SL/ZizkaDB)** — Audit trail database for AI agents. Tamper-evident, checksum-backed decision logs with session replay and time-travel debugging to support EU AI Act Article 12 record-keeping. Drift detection, MCP, Python &amp; TypeScript SDKs. Self-host or cloud
  <sub>★ 195 · Python · AGPL-3.0 · pip · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install zizkadb-sdk`</sub>

## FineTune

- **[unsloth](https://github.com/unslothai/unsloth)** — Finetune Llama 3.3, DeepSeek-R1 &amp; Reasoning LLMs 2x faster with 70% less memory! 🦥
  <sub>★ 85.2k · Python · Apache-2.0 · winget · pushed 2026-12-25 · Win · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`winget install --id UnslothAI.Unsloth -e`</sub>
- **[LLaMa-Factory](https://github.com/hiyouga/LlamaFactory)** — Unified Efficient Fine-Tuning of 100+ LLMs &amp; VLMs (ACL 2024)
  <sub>★ 76.7k · Python · Apache-2.0 · docker · pushed 2026-12-25 · Win? · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`docker run -it --rm --gpus=all --ipc=host hiyouga/llamafactory:latest`</sub>
- **[Swift](https://github.com/modelscope/ms-swift)** — Use PEFT or Full-parameter to finetune 450+ LLMs (Qwen2.5, InternLM3, GLM4, Llama3.3, Mistral, Yi1.5, Baichuan2, DeepSeek-R1, ...) and 150+ MLLMs (Qwen2.5-VL, Qwen2-Audio, Llama3.2-Vision, Llava, InternVL2.5, MiniCPM-V-2.6, GLM4v, Xcomposer2.5, Yi-VL, DeepSeek-VL2, Phi3.5-Vision, GOT-OCR2, ...)
  <sub>★ 16.4k · Python · Apache-2.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install 'ms-swift>5.0.0-dev'`</sub>
- **[Axolotl](https://github.com/axolotl-ai-cloud/axolotl)** — Go ahead and axolotl questions
  <sub>★ 12.8k · Python · Apache-2.0 · docker · pushed 2026-12-23 · WSL2 · Linux · Docker</sub>
  <sub>`docker run --gpus '"all"' --ipc=host --rm -it axolotlai/axolotl:main-latest`</sub>
- **[LMFlow](https://github.com/OptimalScale/LMFlow)** — An Extensible Toolkit for Finetuning and Inference of Large Foundation Models. Large Models for All
  <sub>★ 8.5k · Python · Apache-2.0 · pip · pushed 2026-08-10 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install lmflow-finetune`</sub>
- **[MLX-VLM](https://github.com/Neywa-Labs/mlx-vlm)** — MLX-VLM is a package for inference and fine-tuning of Vision Language Models (VLMs) on your Mac using MLX
  <sub>★ 6k · Python · MIT · pip · pushed 2026-12-24 · Win? · WSL2 · macOS? · Linux?</sub>
  <sub>`pip install -U mlx-vlm`</sub>
- **[torchtune](https://github.com/meta-pytorch/torchtune)** — PyTorch native post-training library
  <sub>★ 5.8k · Python · BSD-3-Clause · pip · pushed 2026-11-19 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install torchtune`</sub>
- **[Transformer Lab](https://github.com/transformerlab/transformerlab-app)** — Open Source Application for Advanced LLM Engineering: interact, train, fine-tune, and evaluate large language models on your own computer
  <sub>★ 5.2k · Python · AGPL-3.0 · pip · pushed 2026-12-13 · Win · WSL2 · macOS · Linux</sub>
  <sub>`pip install transformerlab`</sub>
- **[maestro](https://github.com/roboflow/maestro)** — streamline the fine-tuning process for multimodal models: PaliGemma 2, Florence-2, and Qwen2.5-VL
  <sub>★ 2.7k · Python · Apache-2.0 · pip · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install "maestro[paligemma_2]"`</sub>
- **[EasyLM](https://github.com/young-geng/EasyLM)** — Large language models (LLMs) made easy, EasyLM is a one stop solution for pre-training, finetuning, evaluating and serving LLMs in JAX/Flax
  <sub>★ 2.5k · Python · Apache-2.0 · clone · pushed 2024-08-13 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/young-geng/EasyLM.git`</sub>
- **[Overmind](https://github.com/overmind-core/overmind)** — Turn production traces into specialised models you own: curate datasets from traces, evaluate, LoRA fine-tune open-weight models and serve them behind an OpenAI-compatible API
  <sub>★ 827 · Python · AGPL-3.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install "overmind[tracing]"`</sub>

## Framework

- **[ColossalAI](https://github.com/hpcaitech/ColossalAI)** — Making large AI models cheaper, faster and more accessible
  <sub>★ 41.4k · Python · Apache-2.0 · pip · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install colossalai`</sub>
- **[MLX](https://github.com/ml-explore/mlx)** — MLX: An array framework for Apple silicon
  <sub>★ 29.6k · C++ · MIT · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install mlx`</sub>
- **[Candle](https://github.com/huggingface/candle)** — Minimalist ML framework for Rust
  <sub>★ 21.6k · Rust · Apache-2.0 · source · pushed 2026-12-17 · Win? · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/huggingface/candle.git`</sub>
- **[Ludwig](https://github.com/ludwig-ai/ludwig)** — Low-code framework for building custom LLMs, neural networks, and other AI models
  <sub>★ 11.8k · Python · Apache-2.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install ludwig # core`</sub>
- **[MaxText](https://github.com/AI-Hypercomputer/maxtext)** — A simple, performant and scalable Jax LLM!
  <sub>★ 2.5k · Python · Apache-2.0 · source · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/google/maxtext.git`</sub>
- **[AXLearn](https://github.com/apple/axlearn)** — An Extensible Deep Learning Library
  <sub>★ 2.4k · Python · Apache-2.0 · source · pushed 2026-07-08 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/apple/axlearn.git`</sub>
- **[DLRover](https://github.com/intelligent-machine-learning/dlrover)** — DLRover: An Automatic Distributed Deep Learning System
  <sub>★ 1.7k · Python · pip · pushed 2026-11-24 · Win? · WSL2? · macOS? · Linux</sub>
  <sub>`pip install dlrover[k8s, torch]`</sub>

## Agentic RL

- **[verl](https://github.com/verl-project/verl)** — verl: Volcano Engine Reinforcement Learning for LLMs
  <sub>★ 24.7k · Python · Apache-2.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install verl@git+…@<sha>`</sub>
- **[slime](https://github.com/THUDM/slime)** — slime is an LLM post-training framework for RL Scaling
  <sub>★ 9k · Python · Apache-2.0 · source · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/THUDM/slime.git`</sub>
- **[AReaL](https://github.com/areal-project/AReaL)** — Lightning-Fast RL for LLM Reasoning and Agents. Made Simple &amp; Flexible
  <sub>★ 6k · Python · Apache-2.0 · clone · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/areal-project/AReaL`</sub>
- **[rLLM](https://github.com/rllm-org/rllm)** — Democratizing Reinforcement Learning for LLMs
  <sub>★ 6k · Python · Apache-2.0 · source · pushed 2026-12-18 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/rllm-org/rllm.git`</sub>

## RLHF

- **[OpenRLHF](https://github.com/OpenRLHF/OpenRLHF)** — An Easy-to-use, Scalable and High-performance RLHF Framework (70B+ PPO Full Tuning &amp; Iterative DPO &amp; LoRA &amp; RingAttention &amp; RFT)
  <sub>★ 10.2k · Python · Apache-2.0 · pip · pushed 2026-12-17 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install openrlhf # Basic`</sub>
- **[Self-RLHF](https://github.com/PKU-Alignment/safe-rlhf)** — Safe RLHF: Constrained Value Alignment via Safe Reinforcement Learning from Human Feedback
  <sub>★ 1.6k · Python · Apache-2.0 · clone · pushed 2026-12-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/PKU-Alignment/safe-rlhf.git`</sub>

## Chatbot

- **[Open WebUI](https://github.com/open-webui/open-webui)** — User-friendly AI Interface (Supports Ollama, OpenAI API, ...)
  <sub>★ 162k · Svelte · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install open-webui`</sub>
- **[NextChat](https://github.com/ChatGPTNextWeb/NextChat)** — Light and Fast AI Assistant. Support: Web | iOS | MacOS | Android | Linux | Windows
  <sub>★ 89k · TypeScript · MIT · source · pushed 2026-10-20 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`git clone https://github.com/ChatGPTNextWeb/NextChat.git`</sub>
- **[Lobe Chat](https://github.com/lobehub/lobehub)** — Lobe Chat - an open-source, modern-design AI chat framework. Supports Multi AI Providers( OpenAI / Claude 3 / Gemini / Ollama / DeepSeek / Qwen), Knowledge Base (file upload / knowledge management / RAG ), Multi-Modals (Plugins/Artifacts) and Thinking. One-click FREE deployment of your private ChatGPT/ Claude / DeepSeek application
  <sub>★ 86.9k · TypeScript · npx · pushed 2026-12-25 · Win? · WSL2 · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @lobehub/market-cli login`</sub>
- **[AnythingLLM](https://github.com/Mintplex-Labs/anything-llm)** — The all-in-one Desktop &amp; Docker AI application with built-in RAG, AI agents, No-code agent builder, MCP compatibility, and more
  <sub>★ 69.6k · JavaScript · MIT · source · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/Mintplex-Labs/anything-llm.git`</sub>
- **[PrivateGPT](https://github.com/zylon-ai/private-gpt)** — Interact with your documents using the power of GPT, 100% privately, no data leaks
  <sub>★ 57.7k · Python · Apache-2.0 · brew · pushed 2026-12-23 · Win? · WSL2? · macOS · Linux?</sub>
  <sub>`brew install private-gpt`</sub>
- **[Cherry Studio](https://github.com/CherryHQ/cherry-studio)** — Cherry Studio is a desktop client that supports for multiple LLM providers. Support deepseek-r1
  <sub>★ 54.8k · TypeScript · AGPL-3.0 · source · pushed 2026-12-25 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/CherryHQ/cherry-studio.git`</sub>
- **[Jan](https://github.com/janhq/jan)** — Jan is an open source alternative to ChatGPT that runs 100% offline on your computer
  <sub>★ 46.9k · Rust · clone · pushed 2026-11-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/janhq/jan`</sub>
- **[Gradio](https://github.com/gradio-app/gradio)** — Build and share delightful machine learning apps, all in Python. 🌟 Star to support our work!
  <sub>★ 44.4k · Python · Apache-2.0 · pip · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install --upgrade gradio`</sub>
- **[FastChat](https://github.com/lm-sys/FastChat)** — An open platform for training, serving, and evaluating large language models. Release repo for Vicuna and Chatbot Arena
  <sub>★ 39.6k · Python · Apache-2.0 · clone · pushed 2026-05-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/lm-sys/FastChat.git`</sub>
- **[Chatbot UI](https://github.com/mckaywrigley/chatbot-ui)** — AI chat for any model
  <sub>★ 33.3k · TypeScript · MIT · clone · pushed 2024-08-03 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/mckaywrigley/chatbot-ui.git`</sub>
- **[opcode](https://github.com/winfunc/opcode)** — A powerful GUI app and Toolkit for Claude Code - Create custom agents, manage interactive Claude Code sessions, run secure background agents, and more
  <sub>★ 22.5k · TypeScript · AGPL-3.0 · clone · pushed 2026-11-06 · Win? · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/getAsterisk/opcode.git`</sub>
- **[Chat SDK](https://github.com/vercel/chatbot)** — A full-featured, hackable Next.js AI chatbot built by Vercel
  <sub>★ 21.1k · TypeScript · npm · pushed 2026-11-03 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g vercel`</sub>
- **[LLM](https://github.com/simonw/llm)** — Access large language models from the command-line
  <sub>★ 13k · Python · Apache-2.0 · uv · pushed 2026-12-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install llm`</sub>
- **[5ire](https://github.com/nanbingxyz/5ire)** — 5ire is a cross-platform desktop AI assistant, MCP client. It compatible with major service providers, supports local knowledge base and tools via model context protocol servers
  <sub>★ 5.4k · TypeScript · source · pushed 2026-12-10 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/nanbingxyz/5ire.git`</sub>
- **[Off Grid AI Desktop](https://github.com/off-grid-ai/OGAD)** — Your private, on-device personal AI assistant for macOS, Windows and Linux. Chat, create, search files, and connect tools with local models. Includes an OpenAI-compatible API. Opt-in Pro sees, remembers, reflects, and acts with your approval, for one payment. No cloud or account
  <sub>★ 226 · TypeScript · AGPL-3.0 · clone · pushed 2026-12-25 · macOS</sub>
  <sub>`git clone https://github.com/off-grid-ai/OGAD.git`</sub>

## Sandbox

- **[Daytona](https://github.com/daytonaio/daytona)** — Daytona is a Secure and Elastic Infrastructure for Running AI-Generated Code
  <sub>★ 71.1k · pip · pushed 2026-07-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install daytona`</sub>
- **[OpenSandbox](https://github.com/opensandbox-group/OpenSandbox)** — Secure, Fast, and Extensible Sandbox runtime for AI agents
  <sub>★ 18.6k · Go · Apache-2.0 · uv · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`uvx opensandbox-server@1.3.1 init-config ~/.sandbox.toml --example docker`</sub>
- **[CubeSandbox](https://github.com/TencentCloud/CubeSandbox)** — Instant, Concurrent, Secure &amp; Lightweight Sandbox for AI Agents
  <sub>★ 13.7k · Go · source · pushed 2026-12-24 · WSL2? · Linux</sub>
  <sub>`git clone https://github.com/TencentCloud/CubeSandbox.git`</sub>
- **[microsandbox](https://github.com/superradcompany/microsandbox)** — Easy, fast, programmable and local-first microVM runtime and library
  <sub>★ 9.6k · Rust · Apache-2.0 · source · pushed 2026-12-24 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/superradcompany/microsandbox.git`</sub>
- **[MXC](https://github.com/microsoft/mxc)** — Policy-driven, layered isolation and containment
  <sub>★ 3.3k · Rust · MIT · source · pushed 2026-12-23 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/microsoft/mxc.git`</sub>
- **[BoxLite](https://github.com/boxlite-ai/boxlite)** — The micro-VM for AI agents — light enough to embed on your laptop, elastic enough to power an agentic cloud
  <sub>★ 2.8k · TypeScript · Apache-2.0 · cargo · pushed 2026-12-25 · Win? · WSL2 · macOS · Linux</sub>
  <sub>`cargo install boxlite-cli`</sub>
- **[SPACE](https://github.com/perplexityai/SPACE)** — Sandboxed Platform for Agentic Code Execution: pluggable-runtime sandboxes for running agent and user code in isolation
  <sub>★ 2.2k · Rust · Apache-2.0 · source · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/perplexityai/SPACE.git`</sub>
- **[Lizard Sandboxes](https://github.com/lizard-build/lizard-sdk)** — Lizard SDK for TypeScript and Python. Boot Lizard Sandboxes, Firecracker microVMs for AI agents, then run commands, read and write files, open HTTPS ports, pause, resume and snapshot. Docs: https://lizard.build/docs/sandboxes
  <sub>★ 3 · Python · Apache-2.0 · pip · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install "lizard-sdk[openai-agents]"`</sub>
- **[E2B](https://github.com/e2b-dev/E2B)** — Secure open source cloud runtime for AI apps &amp; AI agents
  <sub>source</sub>
  <sub>`git clone https://github.com/e2b-dev/E2B.git`</sub>
- **[TestMu Embody](https://github.com/LambdaTest/embody)** — TestMu Embody: give your AI agent its own machine. Real iPhones and Android phones, Android emulators, Macs with the iOS Simulator, Linux desktops and cloud browsers (Chrome over CDP), through one hosted MCP server. Docs, agent skills and the issue tracker
  <sub>source · WSL2? · Linux?</sub>
  <sub>`git clone https://github.com/LambdaTest/embody.git`</sub>

## Application Framework

- **[PostHog](https://github.com/PostHog/posthog)** — PostHog provides open-source web &amp; product analytics, session recording, feature flagging and A/B testing that you can self-host. Get started - free
  <sub>★ 41.8k · Python · npx · pushed 2026-12-22 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @posthog/wizard mcp add`</sub>
- **[Langfuse](https://github.com/langfuse/langfuse)** — Open source LLM engineering platform: LLM Observability, metrics, evals, prompt management, playground, datasets. Integrates with OpenTelemetry, Langchain, OpenAI SDK, LiteLLM, and more. 🍊YC W23
  <sub>★ 39k · TypeScript · npx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add langfuse/skills --skill "langfuse"`</sub>
- **[DeepEval](https://github.com/confident-ai/deepeval)** — The LLM Evaluation Framework
  <sub>★ 20.5k · Python · Apache-2.0 · pip · pushed 2026-12-21 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install -U deepeval`</sub>
- **[ragas](https://github.com/vibrantlabsai/ragas)** — Supercharge Your LLM Application Evaluations 🚀
  <sub>★ 16.7k · Python · Apache-2.0 · pip · pushed 2026-11-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install ragas`</sub>
- **[Evidently](https://github.com/evidentlyai/evidently)** — Evidently is ​​an open-source ML and LLM observability framework. Evaluate, test, and monitor any AI-powered system or data pipeline. From tabular data to Gen AI. 100+ metrics
  <sub>★ 8.2k · Jupyter Notebook · Apache-2.0 · pip · pushed 2026-09-29 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install evidently`</sub>
- **[Future AGI](https://github.com/future-agi/future-agi)** — Open-source, end-to-end platform for evaluating, observing, and improving LLM and AI agent applications. Tracing · Evals · Simulations · Datasets · Gateway · Guardrails. Self-hostable. Apache 2.0
  <sub>★ 5.2k · Python · Apache-2.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install futureagi`</sub>
- **[OpenLIT](https://github.com/openlit/openlit)** — Open source platform for AI Engineering: OpenTelemetry-native LLM Observability, GPU Monitoring, Guardrails, Evaluations, Prompt Management, Vault, Playground. 🚀💻 Integrates with 50+ LLM Providers, VectorDBs, Agent Frameworks and GPUs
  <sub>★ 3.2k · TypeScript · Apache-2.0 · pip · pushed 2026-12-25 · Win · WSL2? · macOS · Linux · Docker</sub>
  <sub>`pip install openlit`</sub>
- **[Weave](https://github.com/wandb/weave)** — Weave is a toolkit for developing AI-powered applications, built by Weights &amp; Biases
  <sub>★ 1.2k · Python · Apache-2.0 · pip · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install weave openai-agents requests`</sub>
- **[Cordum.io](https://github.com/cordum-io/cordum)** — Cordum (cordum.io) is a platform-only control plane for autonomous AI Agents and external workers. It uses NATS for the bus, Redis for state and payload pointers, and CAP v2 wire contracts for jobs, results, and heartbeats. Workers and product packs live outside this repo.Core cordum
  <sub>★ 504 · Go · helm · pushed 2026-12-22 · Win? · WSL2 · Linux · Docker</sub>
  <sub>`helm install cordum oci://ghcr.io/cordum-io/cordum/charts/cordum \`</sub>
- **[Neurolink](https://github.com/juspay/neurolink)** — Universal AI Development Platform with MCP server integration, multi-provider support, and professional CLI. Build, test, and deploy AI applications with multiple ai providers
  <sub>★ 183 · TypeScript · MIT · npx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @juspay/neurolink --help`</sub>
- **[Helicone](https://github.com/Helicone/helicone)** — Open source LLM observability platform. One line of code to monitor, evaluate, and experiment. YC W23 🍓
  <sub>source</sub>
  <sub>`git clone https://github.com/helicone/helicone.git`</sub>
- **[phoenix](https://github.com/Arize-ai/phoenix)** — AI Observability &amp; Evaluation
  <sub>source</sub>
  <sub>`git clone https://github.com/arize-ai/phoenix.git`</sub>

## Benchmark

- **[opik](https://github.com/comet-ml/opik)** — Debug, evaluate, and monitor your LLM applications, RAG systems, and agentic workflows with comprehensive tracing, automated evaluations, and production-ready dashboards
  <sub>★ 23.7k · Java · Apache-2.0 · npx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx add-mcp https://www.comet.com/opik/api/v1/mcp --name opik-mcp`</sub>
- **[lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)** — A framework for few-shot evaluation of language models
  <sub>★ 14.7k · Python · MIT · source · pushed 2026-12-21 · Win · WSL2? · macOS · Linux</sub>
  <sub>`git clone https://github.com/EleutherAI/lm-evaluation-harness.git`</sub>
- **[OpenCompass](https://github.com/open-compass/opencompass)** — OpenCompass is an LLM evaluation platform, supporting a wide range of models (Llama3, Mistral, InternLM2,GPT-4,LLaMa2, Qwen,GLM, Claude, etc) over 100+ datasets
  <sub>★ 7.7k · Python · Apache-2.0 · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install -U opencompass`</sub>
- **[AgentBench](https://github.com/THUDM/AgentBench)** — A Comprehensive Benchmark to Evaluate LLMs as Agents (ICLR'24)
  <sub>★ 3.9k · Python · Apache-2.0 · source · pushed 2026-02-08 · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/THUDM/AgentBench.git`</sub>
- **[terminal-bench](https://github.com/harbor-framework/terminal-bench-1)** — A benchmark for LLMs on complicated tasks in the terminal
  <sub>★ 2.6k · Python · Apache-2.0 · uv · pushed 2026-07-11 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`uv tool install terminal-bench`</sub>
- **[MLE-bench](https://github.com/openai/mle-bench/)** — MLE-bench is a benchmark for measuring how well AI agents perform at machine learning engineering
  <sub>★ 1.8k · Python · source · pushed 2026-12-22 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/openai/mle-bench/.git`</sub>
- **[LiveBench](https://github.com/LiveBench/LiveBench)** — LiveBench: A Challenging, Contamination-Free LLM Benchmark
  <sub>★ 1.4k · Python · Apache-2.0 · clone · pushed 2026-12-16 · WSL2 · macOS? · Linux · Docker</sub>
  <sub>`git clone https://github.com/LiveBench/LiveBench.git`</sub>
- **[LongBench](https://github.com/THUDM/LongBench)** — LongBench v2 and LongBench (ACL 2024)
  <sub>★ 1.3k · Python · MIT · source · pushed 2025-01-15 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/THUDM/LongBench.git`</sub>
- **[genai-bench](https://github.com/sgl-project/genai-bench)** — Genai-bench is a powerful benchmark tool designed for comprehensive token-level performance evaluation of large language model (LLM) serving systems
  <sub>★ 338 · Python · MIT · pip · pushed 2026-10-14 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install genai-bench`</sub>
- **[Inference Perf](https://github.com/kubernetes-sigs/inference-perf)** — GenAI inference performance benchmarking tool
  <sub>★ 291 · Python · Apache-2.0 · pip · pushed 2026-12-23 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install inference-perf`</sub>
- **[skill-optimizer](https://github.com/fastxyz/skill-optimizer)** — Benchmark and self-optimize SDK/CLI/MCP guidance so every agent model can use your tool reliably
  <sub>★ 87 · TypeScript · MIT · npx · pushed 2026-05-28 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx skills add fastxyz/skill-optimizer --skill skill-optimizer -a cursor -y`</sub>
- **[ASQI Engineer](https://github.com/asqi-engineer/asqi-engineer)** — ASQI (AI Solutions Quality Index) Engineer - run containerised AI tests and map to score cards!
  <sub>★ 66 · Python · Apache-2.0 · pip · pushed 2026-08-12 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`pip install asqi-engineer`</sub>
- **[Inference Benchmark](https://github.com/AI-Hypercomputer/inference-benchmark)** — A model server agnostic inference benchmarking tool that can be used to benchmark LLMs running on differet infrastructure like GPU and TPU. It can also be run on a GKE cluster as a container
  <sub>★ 22 · Python · Apache-2.0 · source · pushed 2026-03-11 · WSL2 · Linux · Docker</sub>
  <sub>`git clone https://github.com/AI-Hypercomputer/inference-benchmark.git`</sub>
- **[multi-lora-bench](https://github.com/gydeai/multi-lora-bench)** — How many LoRA adapters can one 24 GB GPU serve? 39 Qwen3-8B adapters on an A30 with vLLM: scripts, flags and raw results
  <sub>Python · MIT · source · pushed 2026-11-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/gydeai/multi-lora-bench.git`</sub>
- **[Decision Models as Guardrails](https://github.com/raxITlabs/decision-models-as-guardrails)** — Can a decision model replace your guardrail? Open benchmark of 19 systems (Jev, Clef, Strands Deciders, the Perplexity and OpenAI Decisions APIs, Bedrock Guardrails) on the same 9,975 checks, scored on accuracy and cost
  <sub>Python · Apache-2.0 · source · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/raxITlabs/decision-models-as-guardrails.git`</sub>

## Observation

- **[wandb](https://github.com/wandb/wandb)** — The AI developer platform. Use Weights &amp; Biases to train and fine-tune models, and manage models from experimentation to production
  <sub>★ 11.4k · Python · MIT · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install wandb`</sub>
- **[Failproof](https://github.com/FailproofAI/failproofai)** — Observability and enforcement for AI agent harnesses. Capture every run and runtime reliability with policy enforcement. 40 built-in policies, a local dashboard, no account required with a generous free cloud plan
  <sub>★ 10.6k · TypeScript · npm · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm install -g failproofai`</sub>
- **[OpenLLMetry](https://github.com/traceloop/openllmetry)** — Open-source observability for your LLM application, based on OpenTelemetry
  <sub>★ 7.6k · Python · Apache-2.0 · pip · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install traceloop-sdk`</sub>
- **[Latitude](https://github.com/latitude-dev/latitude-llm)** — Latitude is the open-source ai monitoring platform
  <sub>★ 4.8k · TypeScript · MIT · npx · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y @latitude-data/claude-code-telemetry install`</sub>
- **[traceroot](https://github.com/traceroot-ai/traceroot)** — traceroot: the open-source platform that continuously improves your ai agents
  <sub>★ 1.7k · TypeScript · npx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx -y traceroot-cli@latest setup`</sub>
- **[OrcaReplay](https://github.com/Continuum-AI-Corp/OrcaReplay)** — Record, replay and fork debugger for AI agents. Records a run below the harness, replays it offline with the network off, and forks it from any checkpoint onto another model
  <sub>★ 1.2k · TypeScript · Apache-2.0 · npm · pushed 2026-10-01 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npm i -g orcareplay # the package is orcareplay`</sub>
- **[Tracekit](https://github.com/Cygnux-Labs/Tracekit)** — Tamper-evident tracing, policy gates and cross-checks for AI agents: see what the agent did, and why
  <sub>★ 1k · Python · MIT · npx · pushed 2026-12-11 · Win? · WSL2? · macOS? · Linux? · Docker</sub>
  <sub>`npx @cygnuxlabs/tracekit up`</sub>
- **[ClawMetry](https://github.com/vivekchand/clawmetry)** — Self-hosted observability for coding agents. Reads the session logs runtimes already write on disk, so there is no SDK and nothing in the request path
  <sub>★ 444 · Python · MIT · npx · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`npx skills add vivekchand/clawmetry --skill agent-kill-switch`</sub>
- **[Observatory](https://github.com/The-Context-Company/observatory)** — Open-source TypeScript and Python SDKs for instrumenting AI agents and analyzing production runs, traces, sessions, feedback, and recurring patterns
  <sub>★ 124 · TypeScript · MIT · source · pushed 2026-09-16 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/The-Context-Company/observatory.git`</sub>
- **[LLMeter](https://github.com/amedinat/LLMeter)** — Open-source LLM cost monitoring with per-customer cost attribution. Polls provider billing APIs (OpenAI, Anthropic, DeepSeek, OpenRouter) directly — no proxy or code changes — with budget alerts before surprise bills
  <sub>★ 8 · TypeScript · AGPL-3.0 · clone · pushed 2026-12-24 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/amedinat/LLMeter.git`</sub>
- **[OpenSpans](https://github.com/openspans/openspans)** — Open-source router for AI agent traces. Receives OpenTelemetry spans once and delivers them to Langfuse, Braintrust, Datadog, LangSmith, S3 and other destinations, with sampling, filtering and PII redaction set per destination
  <sub>★ 8 · Rust · Apache-2.0 · npx · pushed 2026-12-24 · Win? · WSL2? · macOS · Linux · Docker</sub>
  <sub>`npx openspans doctor # or: uvx openspans doctor`</sub>
- **[Uncoil](https://github.com/Uncoil-dev/Uncoil)** — Open-source (MIT) tracing for AI agents and LLM apps: step-by-step runs, the step that failed, and cost per run
  <sub>★ 6 · TypeScript · MIT · pip · pushed 2026-12-25 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install uncoil-sdk`</sub>
- **[Vobo](https://github.com/getbeton/vobo)** — Open-source human review for AI output. Anchored comments and a hashed evidence chain
  <sub>★ 6 · TypeScript · Apache-2.0 · clone · pushed 2026-11-09 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`git clone https://github.com/getbeton/vobo.git`</sub>
- **[Rius](https://github.com/glassflow/rius-sdk-python)** — OpenTelemetry-native agent observability by GlassFlow: trace every LLM call, tool call and agent step, with cost per call, alerts, and Claude Code session tracing (Codex and Cursor in beta). MIT Python SDK for a managed backend
  <sub>★ 3 · Python · MIT · pip · pushed 2026-12-20 · Win? · WSL2? · macOS? · Linux?</sub>
  <sub>`pip install glassflow-rius`</sub>


---

Snapshot 2026-12-25. Stars, language, licence and last-push come from the GitHub API and drift daily.

Filter the same data in the browser on the [Atlas site](https://aaa.jeremyfhall.com/catalog/). Spreadsheet edition: retired. The last copy, built 2026-10-22, stays available but is no longer updated. The website is the maintained edition. Its last workbooks: [dark](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-DARK.xlsx) · [light](https://github.com/crazy54/awesome-agentic-atlas/releases/download/v2026.10.22/Awesome-Agentic-Atlas-LIGHT.xlsx).
