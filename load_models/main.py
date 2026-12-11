"""Download the GPT-2 (124M) model weights and tokenizer files from Hugging Face.

Uses only the standard library, so no extra packages are needed.
Files are saved to ./gpt2/ next to where you run the script.
"""

import os
import urllib.request

REPO = "openai-community/gpt2"
FILES = [
    "config.json",
    "generation_config.json",
    "model.safetensors",   # the weights
    "vocab.json",          # tokenizer
    "merges.txt",          # tokenizer
    "tokenizer.json",      # tokenizer
]
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gpt2")


def download(filename: str) -> None:
    url = f"https://huggingface.co/{REPO}/resolve/main/{filename}"
    dest = os.path.join(OUT_DIR, filename)
    if os.path.exists(dest):
        print(f"skip  {filename} (already exists)")
        return
    print(f"get   {filename}")
    urllib.request.urlretrieve(url, dest)


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    for name in FILES:
        download(name)
    print(f"done. files saved to {OUT_DIR}")


if __name__ == "__main__":
    main()
