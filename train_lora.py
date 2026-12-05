"""
LoRA SFT starter (not run as part of this scaffold).
Prepare data/train.jsonl with {"text": "..."} rows from lawful, reviewed public documents.
Do not include held-out test documents. Verify model licence and <=1.5B parameter limit.
Install requirements-ml.txt first. GPU/QLoRA configuration varies by hardware.
"""
import os,json
from datasets import Dataset
from transformers import AutoTokenizer,AutoModelForCausalLM,TrainingArguments
from peft import LoraConfig
from trl import SFTTrainer
model_id=os.environ.get("MODEL_ID","Qwen/Qwen2.5-0.5B-Instruct")
path="data/train.jsonl"
if not os.path.exists(path): raise SystemExit("Missing data/train.jsonl; prepare lawful training data first.")
rows=[json.loads(x) for x in open(path,encoding="utf-8") if x.strip()]
ds=Dataset.from_list(rows)
tok=AutoTokenizer.from_pretrained(model_id)
model=AutoModelForCausalLM.from_pretrained(model_id,device_map="auto")
cfg=LoraConfig(r=8,lora_alpha=16,lora_dropout=0.05,target_modules="all-linear",task_type="CAUSAL_LM")
args=TrainingArguments(output_dir="outputs/defence-lora",per_device_train_batch_size=1,
 gradient_accumulation_steps=8,learning_rate=2e-4,num_train_epochs=2,
 logging_steps=10,save_strategy="epoch",report_to="none")
trainer=SFTTrainer(model=model,args=args,train_dataset=ds,peft_config=cfg,processing_class=tok)
trainer.train();trainer.save_model("outputs/defence-lora");tok.save_pretrained("outputs/defence-lora")
