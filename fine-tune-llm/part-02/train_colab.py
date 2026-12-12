"""Fine-tune Qwen3-0.6B on your own chat examples with a LoRA, in a free Google Colab notebook.

Written on 2026-12-12 from the makers' docs (Hugging Face TRL, PEFT, Datasets and
Transformers; Qwen's model card; Google's Gemma cookbook; llama.cpp's quantize README).
NOT RUN for the video: every output shown in the video is labelled "Example output".

How to use it (details in README.md):
  1. In Colab: Runtime > Change runtime type, then T4 GPU under Hardware accelerator.
  2. Upload this file and support_replies.jsonl (into a folder called data, or next to
     this file: the script looks in both places).
  3. In a code cell, run:   !python train_colab.py
  4. Download support-model-q8_0.gguf when it finishes, and use the Modelfile with Ollama.

The 50 examples in data/support_replies.jsonl are INVENTED for this video (a made-up
bike shop). Replace them with your own invented or openly licensed examples. Never put
personal data, passwords or API keys in training data.

Base model: Qwen/Qwen3-0.6B, Apache 2.0 licence (model card, checked 2026-12-12).
"""

import os
import subprocess
import sys

# ---- Settings: the three that matter most are RANK, LEARNING_RATE and EPOCHS ----
MODEL_ID = "Qwen/Qwen3-0.6B"            # TRL's own SFT example model; Apache 2.0
DATA_FILES = ["data/support_replies.jsonl", "support_replies.jsonl"]
RANK = 16                               # LoRA rank: the size of the add-on (TRL: typical 8, 16, 32, 64)
LEARNING_RATE = 2e-4                    # TRL docs: SFT with LoRA, 2.0e-4 (10x the full fine-tune rate)
EPOCHS = 3                              # passes over the data; more is not better (overfitting)
TEST_QUESTION = "My front light flickers when I ride over bumps. Any ideas?"
LORA_DIR = "support-lora"               # the LoRA adapter only (a few MB)
MERGED_DIR = "support-merged"           # base model + LoRA merged, for conversion
GGUF_FILE = "support-model-q8_0.gguf"   # the single file Ollama runs


def pip_install(*packages):
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", *packages], check=True)


# Step 0: libraries (Colab already has PyTorch). Upgrades TRL, PEFT, Transformers, Datasets.
pip_install("-U", "trl", "peft", "transformers", "datasets", "accelerate")

import torch  # noqa: E402
from datasets import load_dataset  # noqa: E402
from peft import LoraConfig, PeftModel  # noqa: E402
from transformers import AutoModelForCausalLM, AutoTokenizer  # noqa: E402
from trl import SFTConfig, SFTTrainer  # noqa: E402

# Step 1: check for a GPU. Without one, training on Colab's CPU would crawl.
if not torch.cuda.is_available():
    sys.exit("No GPU found. In Colab: Runtime > Change runtime type > T4 GPU, "
             "then run this again. Already ran this once? The GGUF step installs a "
             "CPU-only PyTorch, so pick Runtime > Disconnect and delete runtime first.")

# TRL's SFTConfig turns bfloat16 on by default. Google's Gemma QLoRA notebook (written
# for a T4) uses bfloat16 only at compute capability 8 or higher, float16 otherwise.
USE_BF16 = torch.cuda.get_device_capability()[0] >= 8
DTYPE = torch.bfloat16 if USE_BF16 else torch.float16
print(f"GPU: {torch.cuda.get_device_name(0)}, training in {'bfloat16' if USE_BF16 else 'float16'}")

data_file = next((f for f in DATA_FILES if os.path.exists(f)), None)
if data_file is None:
    sys.exit("Can't find support_replies.jsonl. Upload it into a folder called data, "
             "or next to this script.")

# Step 2: load the examples. One JSON object per line, in TRL's conversational format:
# {"messages": [{"role": "user", "content": "..."}, {"role": "assistant", "content": "..."}]}
dataset = load_dataset("json", data_files=data_file, split="train")
print(f"Loaded {len(dataset)} examples from {data_file}")

tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)


def ask(model, question):
    """Ask one question with Qwen's chat template, thinking mode off, and return the reply."""
    model.eval()  # switch off dropout so the answer doesn't change from run to run
    messages = [{"role": "user", "content": question}]
    text = tokenizer.apply_chat_template(
        messages, tokenize=False, add_generation_prompt=True, enable_thinking=False
    )
    inputs = tokenizer(text, return_tensors="pt").to(model.device)
    with torch.no_grad():
        output = model.generate(**inputs, max_new_tokens=150, do_sample=False)
    return tokenizer.decode(output[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True)


# Step 3: the "before" answer from the base model.
base = AutoModelForCausalLM.from_pretrained(MODEL_ID, dtype=DTYPE, device_map="auto")
print("\nBEFORE:\n" + ask(base, TEST_QUESTION))
del base
torch.cuda.empty_cache()

# Step 4: the LoRA settings (PEFT) and the training settings (TRL).
peft_config = LoraConfig(
    r=RANK,
    lora_alpha=2 * RANK,          # TRL docs: "typically 2x the rank"
    lora_dropout=0.05,
    bias="none",
    task_type="CAUSAL_LM",
    target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
)

training_args = SFTConfig(
    output_dir="checkpoints",
    num_train_epochs=EPOCHS,
    learning_rate=LEARNING_RATE,
    per_device_train_batch_size=4,
    logging_steps=5,               # print the loss every 5 steps
    save_strategy="no",            # keep the disk tidy; we save the LoRA ourselves below
    bf16=USE_BF16,
    fp16=not USE_BF16,
    model_init_kwargs={"dtype": DTYPE},
    report_to="none",
)

trainer = SFTTrainer(
    model=MODEL_ID,
    args=training_args,
    train_dataset=dataset,
    peft_config=peft_config,
)

# Step 5: train, and watch the loss. It should fall; if it drops close to zero on a
# small set, the model is memorising (overfitting): add varied examples, not epochs.
trainer.train()
print("\nLoss by step:")
for row in trainer.state.log_history:
    if "loss" in row:
        print(f"  step {row['step']}: loss {row['loss']:.3f}")

# Step 6: the "after" answer, then save the LoRA on its own (a few MB).
print("\nAFTER:\n" + ask(trainer.model, TEST_QUESTION))
trainer.save_model(LORA_DIR)
tokenizer.save_pretrained(LORA_DIR)
del trainer
torch.cuda.empty_cache()

# Step 7: merge the LoRA into the base model (PEFT's merge_and_unload) and save it.
base = AutoModelForCausalLM.from_pretrained(MODEL_ID, dtype=torch.float16)
merged = PeftModel.from_pretrained(base, LORA_DIR).merge_and_unload()
merged.save_pretrained(MERGED_DIR)
tokenizer.save_pretrained(MERGED_DIR)
print(f"\nMerged model saved to {MERGED_DIR}/")

# Step 8: convert to GGUF with llama.cpp's converter (quantize README: install its
# Python requirements, then convert_hf_to_gguf.py). This runs last on purpose: the
# requirements can replace Colab's PyTorch build, so train again only after
# Runtime > Disconnect and delete runtime. The call below is the same as this command:
# python llama.cpp/convert_hf_to_gguf.py support-merged --outfile support-model-q8_0.gguf --outtype q8_0
if not os.path.isdir("llama.cpp"):
    subprocess.run(["git", "clone", "--depth", "1", "https://github.com/ggml-org/llama.cpp"], check=True)
pip_install("-r", "llama.cpp/requirements.txt")
subprocess.run(
    [sys.executable, "llama.cpp/convert_hf_to_gguf.py", MERGED_DIR,
     "--outfile", GGUF_FILE, "--outtype", "q8_0"],
    check=True,
)
print(f"\nDone: {GGUF_FILE}. Download it from Colab's file list, put it next to the "
      "Modelfile on your computer, then run:")
print("  ollama create support-bot")
print("  ollama run support-bot")
