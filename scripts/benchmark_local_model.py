"""
Benchmark a locally cached Transformers causal LM. Run with network disabled after model files
have been downloaded lawfully and verified. Example:
MODEL_PATH=/models/local-model python scripts/benchmark_local_model.py
This script measures generation throughput and CUDA peak memory; it does not assess quality.
"""
import os,time,torch
from transformers import AutoTokenizer,AutoModelForCausalLM
path=os.environ["MODEL_PATH"]
tok=AutoTokenizer.from_pretrained(path,local_files_only=True)
model=AutoModelForCausalLM.from_pretrained(path,local_files_only=True,device_map="auto")
prompt="Summarise only the facts in this public procurement policy passage: "
inputs=tok(prompt,return_tensors="pt").to(model.device)
if torch.cuda.is_available(): torch.cuda.reset_peak_memory_stats()
t0=time.time()
with torch.no_grad(): out=model.generate(**inputs,max_new_tokens=128,do_sample=False)
elapsed=time.time()-t0
new_tokens=out.shape[1]-inputs["input_ids"].shape[1]
print({"generated_tokens":new_tokens,"seconds":round(elapsed,3),
       "tokens_per_second":round(new_tokens/max(elapsed,1e-9),2),
       "peak_gpu_memory_GB":round(torch.cuda.max_memory_allocated()/1e9,3) if torch.cuda.is_available() else None,
       "device":str(model.device)})
