
import os
import json
import torch

from datasets import Dataset
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import LoraConfig
from trl import SFTTrainer, SFTConfig

# CPU configuration
torch.set_num_threads(4)

model_id = os.environ.get(
    "MODEL_ID",
    "Qwen/Qwen2.5-0.5B-Instruct"
)

path = "data/train.jsonl"
output_dir = "outputs/defence-lora"

if not os.path.exists(path):
    raise SystemExit("Missing data/train.jsonl")

# Load dataset
with open(path, encoding="utf-8") as f:
    rows = [json.loads(line) for line in f if line.strip()]

if not rows or not all(
    isinstance(row.get("text"), str) and row["text"].strip()
    for row in rows
):
    raise SystemExit("Invalid training dataset")

ds = Dataset.from_list(rows)

# Load tokenizer
tok = AutoTokenizer.from_pretrained(model_id)

# Load model on CPU
model = AutoModelForCausalLM.from_pretrained(
    model_id,
    low_cpu_mem_usage=True
)

model.config.use_cache = False

# LoRA configuration
cfg = LoraConfig(
    r=8,
    lora_alpha=16,
    lora_dropout=0.05,
    target_modules="all-linear",
    task_type="CAUSAL_LM"
)

# SFT configuration
args = SFTConfig(
    output_dir=output_dir,
    per_device_train_batch_size=1,
    gradient_accumulation_steps=8,
    learning_rate=2e-4,
    num_train_epochs=2,
    logging_steps=1,
    save_strategy="epoch",
    report_to="none",
    max_length=256,
    dataset_text_field="text",
    packing=False,
    gradient_checkpointing=True,
    dataloader_num_workers=0,
    use_cpu=True
)

# Trainer
trainer = SFTTrainer(
    model=model,
    args=args,
    train_dataset=ds,
    peft_config=cfg,
    processing_class=tok
)

trainer.train()

trainer.save_model(output_dir)
tok.save_pretrained(output_dir)

print("LoRA training completed.")
