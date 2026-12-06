# CPU Quantization Benchmark: Latency & Fidelity Study

Empirical evaluation and benchmarking of post-training model quantization across latency, memory footprint, and accuracy trade-offs for Small Language Models (SLMs).

## Preprint & Citation
* **Preprint (Figshare):** [https://doi.org/10.6084/m9.figshare.35234713](https://doi.org/10.6084/m9.figshare.35234713)
* **Status:** Preprint published on Figshare; manuscript submitted for peer review.

## Quick Start
1. Install the required dependency and pull your target quantized models in Ollama:
```bash
pip install psutil
ollama pull llama3.2:3b-instruct-q4_K_M
ollama pull llama3.2:3b-instruct-q8_0
ollama pull qwen2.5:3b-instruct-q4_K_M
ollama pull qwen2.5:3b-instruct-q8_0
```
2. Run the CPU benchmark script:
```bash
python run_slm_benchmark.py
```
