# qwen38_sft.py: fine-tune Qwen3.8-27B with a QLoRA on your own chats, in Unsloth's free Kaggle notebook.
#
# Written on 2026-12-12 from Unsloth's Qwen3.8 fine-tuning guide (the "SFT recipe",
# https://unsloth.ai/docs/models/qwen3.8/train) and Unsloth's Kaggle notebook
# "Kaggle-Qwen3.8_(27B)-Conversational.ipynb" (github.com/unslothai/notebooks, LGPL-3.0).
# NOT RUN for the video: test it on a throwaway Kaggle account first. No keys, no tokens, no personal data.
#
# How to use it (Kaggle, two T4 GPUs):
#   1. Open Unsloth's Conversational Kaggle notebook from the Qwen3.8 guide.
#   2. In the notebook's Settings, set Accelerator to "GPU T4 x2" (one T4 can't hold the model).
#   3. Run the notebook's own Installation cell first (it pins the library versions that work on Kaggle).
#   4. Upload data/messages.jsonl to the notebook, set DATA_FILE below to where it landed, and run
#      this file's code in a new cell in place of every notebook cell after the Installation cell
#      (running the notebook's own model cell too would load the 27B twice and run out of memory).
#   5. Download the qwen38_lora folder at the end. That small folder is what you take home.

import torch
from datasets import load_dataset

# --- Settings (the free route's values; see the notes) ---
DATA_FILE = "messages.jsonl"  # change to the path of your uploaded file
MODEL_NAME = "unsloth/Qwen3.8-27B"  # Unsloth resolves this to its 4-bit build
MAX_SEQ_LENGTH = 1024  # the Kaggle notebook: "1024 is what two T4s train on"; the code in Unsloth's guide uses 2048
RANK = 8  # the Kaggle notebook's value on two T4s
# (The code in Unsloth's Qwen3.8 guide uses rank 16 and 2048 tokens; the guide names no card for it.)
QUICK_TEST = True  # True: 30 steps, as in the notebook. False: one epoch, a full pass over your data.
MAX_STEPS = 30 if QUICK_TEST else -1  # -1 means "no step limit": the epoch count decides
EPOCHS = 1

# --- 1. Check there is enough GPU memory (from the Kaggle notebook) ---
total_gb = sum(torch.cuda.get_device_properties(i).total_memory
               for i in range(torch.cuda.device_count())) / 2**30
assert total_gb >= 28, (
    f"Qwen3.8-27B in 4-bit needs about 28 GB of GPU memory in total; this machine has {total_gb:.1f} GB. "
    "On Kaggle pick the T4 x2 accelerator (Settings -> Accelerator -> GPU T4 x2)."
)

# --- 2. Load the model in 4-bit (QLoRA) ---
# Don't pass dtype=torch.float16 and don't set fp16=True below: the Kaggle notebook says this
# architecture "produces NaN gradients in pure float16", so Unsloth picks the precision itself.
# Don't pass device_map either: the notebook says Unsloth's default fills one card, then the other.
from unsloth import FastModel

model, tokenizer = FastModel.from_pretrained(
    model_name=MODEL_NAME,
    max_seq_length=MAX_SEQ_LENGTH,
    load_in_4bit=True,
    full_finetuning=False,
)

# --- 3. Add the LoRA: a small add-on of trained changes; the base model stays frozen ---
model = FastModel.get_peft_model(
    model,
    finetune_vision_layers=False,  # text only
    finetune_language_layers=True,
    finetune_attention_modules=True,
    finetune_mlp_modules=True,
    r=RANK,
    lora_alpha=RANK,  # the notebook and the recipe both set alpha equal to the rank
    lora_dropout=0,
    bias="none",
    use_gradient_checkpointing="unsloth",
    random_state=3407,
)

# --- 4. Load your chats and render them with Qwen's own chat template ---
# Each line of the file is {"messages": [{"role": "user", ...}, {"role": "assistant", ...}]}.
# An assistant message may carry "reasoning_content": Qwen3.8's chat template puts it in the
# <think> block. Unsloth's guide: to keep the model's reasoning, "keep at least 75% reasoning data".
dataset = load_dataset("json", data_files=DATA_FILE, split="train")

with_reasoning = sum(1 for row in dataset
                     if any(m.get("reasoning_content") for m in row["messages"] if m["role"] == "assistant"))
share = with_reasoning / len(dataset)
print(f"{len(dataset)} chats, {with_reasoning} with reasoning ({share:.0%}).")
if share < 0.75:
    print("Warning: under 75% reasoning examples. Unsloth's guide says keep at least 75% to preserve reasoning.")


def to_text(examples):
    # The recipe needs a "text" column already rendered with the Qwen chat template.
    texts = [tokenizer.apply_chat_template(convo, tokenize=False, add_generation_prompt=False)
             for convo in examples["messages"]]
    return {"text": texts}


# Keep only the rendered "text" column, so the trainer uses our rendering and not its own chat handling.
dataset = dataset.map(to_text, batched=True, remove_columns=dataset.column_names)

# --- 5. Train ---
from trl import SFTTrainer, SFTConfig

trainer = SFTTrainer(
    model=model,
    tokenizer=tokenizer,
    train_dataset=dataset,
    args=SFTConfig(
        dataset_text_field="text",
        max_length=MAX_SEQ_LENGTH,  # the notebook's argument name (its pinned TRL)
        per_device_train_batch_size=1,  # the notebook: raising the batch size is the fastest way to run out of memory here
        gradient_accumulation_steps=4,
        warmup_steps=5,
        max_steps=MAX_STEPS,
        num_train_epochs=EPOCHS,
        learning_rate=2e-4,
        logging_steps=1,  # prints the loss every step; it should fall
        optim="adamw_8bit",
        weight_decay=0.001,
        lr_scheduler_type="linear",
        seed=3407,
        output_dir="outputs",
        report_to="none",
    ),
)

# Train on the replies only, not on the questions (as the notebook does).
from unsloth.chat_templates import train_on_responses_only

trainer = train_on_responses_only(trainer)
trainer.train()

# --- 6. Save only the LoRA ---
# The Kaggle notebook: a merged Qwen3.8-27B "is about 52 GB on disk, which is more than a Kaggle
# kernel's output quota", so don't merge or export a GGUF here. Save the small add-on and download it.
model.save_pretrained("qwen38_lora")
tokenizer.save_pretrained("qwen38_lora")
print("Saved qwen38_lora. Download that folder; the README's 'After Kaggle' section says what to do next.")
