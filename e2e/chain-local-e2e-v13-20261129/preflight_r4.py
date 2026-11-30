"""Tokenize all unique Qwen requests with the exact local tokenizer."""
from importlib.metadata import version
import os
from pathlib import Path
import sys
from transformers import AutoTokenizer
from prepare_v12 import write
from run_r4 import build_payload, messages_for, verify_assets

root, model = map(Path, sys.argv[1:])
assert os.environ['HF_HUB_OFFLINE']==os.environ['TRANSFORMERS_OFFLINE']=='1'
assert version('vllm')=='0.19.1'
groups = verify_assets(root,'qwen27b')
tokenizer = AutoTokenizer.from_pretrained(model,local_files_only=True,trust_remote_code=False)
unique, table = {}, {}
for group in (g for g in groups if g['backend']=='qwen27b'):
    rows = {}
    for case,expected in group['cases'].items():
        key = (case,group['version'],group['marked'])
        if key not in unique:
            messages = messages_for(root,group,case,expected)
            out = tokenizer.apply_chat_template(messages,tokenize=True,add_generation_prompt=True,enable_thinking=True)
            n = len(out['input_ids'] if hasattr(out,'keys') else out)
            build_payload('qwen27b',group['name'],messages,n)
            unique[key]=n
        rows[case]=unique[key]
    table[group['name']]=rows
assert len(unique)==50 and sum(map(len,table.values()))==90
write(root/'QWEN_CPU_PREFLIGHT_R4.json',table)
print('Tokenized 50 unique prompts, 90 planned Qwen requests, maximum',max(unique.values()),flush=True)
