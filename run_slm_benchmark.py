import time
import platform
import subprocess
import psutil

print("=== SYSTEM SPECS FOR SECTION 3.1 ===")
print(f"OS: {platform.system()} {platform.release()}")
print(f"Processor: {platform.processor()}")
print(f"Total RAM: {psutil.virtual_memory().total / (1024**3):.2f} GB\n")

# Pull models first in terminal:
# ollama pull llama3.2:3b-instruct-q4_K_M
# ollama pull llama3.2:3b-instruct-q8_0
# ollama pull qwen2.5:3b-instruct-q4_K_M
# ollama pull qwen2.5:3b-instruct-q8_0

models = [
    "llama3.2:3b-instruct-q4_K_M",
    "llama3.2:3b-instruct-q8_0",
    "qwen2.5:3b-instruct-q4_K_M",
    "qwen2.5:3b-instruct-q8_0",
]

prompts = [
    "Explain binary search time complexity in two sentences.",
    "Write a Python function to check if a string is a palindrome.",
    "If 5 machines take 5 minutes to make 5 widgets, how long do 100 machines take to make 100 widgets?",
    "Summarize the difference between TCP and UDP in 30 words.",
    "Solve for x: 3x + 7 = 22.",
    "What is the time complexity of merge sort in worst and average cases?",
    "Write a SQL query to find duplicate emails in a Users table.",
    "Explain why quantization reduces LLM memory usage in two sentences.",
    "Calculate 17 * 24 without showing intermediate steps.",
    "Define idempotency in REST APIs with one short example."
]

print("=== RUNNING BENCHMARKS ===")
for model in models:
    latencies, tps_list, ram_peaks = [], [], []
    print(f"\nTesting {model}...")
    for idx, prompt in enumerate(prompts, 1):
        start = time.perf_counter()
        result = subprocess.run(
            ["ollama", "run", model, prompt],
            capture_output=True,
            text=True
        )
        elapsed = time.perf_counter() - start
        if result.returncode != 0:
            print(f"  [!] Error running {model}: {result.stderr.strip()}")
            break
        approx_tokens = max(1, len(result.stdout.split()) * 1.3)
        tps = approx_tokens / elapsed if elapsed > 0 else 0
        ram_gb = psutil.virtual_memory().used / (1024**3)
        latencies.append(elapsed)
        tps_list.append(tps)
        ram_peaks.append(ram_gb)
        print(f"  Prompt {idx}/{len(prompts)}: {elapsed:.2f}s | {tps:.1f} tok/s | RAM: {ram_gb:.2f} GB")

    if latencies:
        print(f"--> SUMMARY [{model}]: Avg Latency = {sum(latencies)/len(latencies):.2f}s | "
              f"Avg Throughput = {sum(tps_list)/len(tps_list):.1f} tok/s | "
              f"Peak System RAM = {max(ram_peaks):.2f} GB")
