import subprocess

prompts = [
    "What is artificial intelligence?",
    "Explain artificial intelligence to a beginner in exactly 3 short sentences."
]

for i, prompt in enumerate(prompts, start=1):
    result = subprocess.run(
        ["ollama", "run", "llama3.2", prompt],
        capture_output=True,
        text=True
    )

    print(f"\n--- Prompt {i} ---")
    print("Input:")
    print(prompt)
    print("\nOutput:")
    print(result.stdout)
