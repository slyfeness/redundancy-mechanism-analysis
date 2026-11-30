"""Tokenize the frozen inputs on CPU using Qwen's exact model template."""
import os
from pathlib import Path
import sys

from prepare_v12 import IDS, read, write
from run_v12 import load_case, verify


def main(root,model):
    assert os.environ['HF_HUB_OFFLINE']==os.environ['TRANSFORMERS_OFFLINE']=='1'
    verify(root)
    from importlib.metadata import version as installed_version
    from transformers import AutoTokenizer
    assert installed_version('vllm')=='0.19.1'
    tok=AutoTokenizer.from_pretrained(model,local_files_only=True,trust_remote_code=False)
    cfg=read(root/'RUN_CONFIG.json')['qwen27b']
    expected=read(root/'CASE_INDEX.json')
    data={}
    for v in ('11','12'):
        items={}
        for a in IDS:
            messages=load_case(root,v,a,expected[a]['steps'])
            encoded=tok.apply_chat_template(messages,tokenize=True,add_generation_prompt=True,enable_thinking=True)
            n=len(encoded['input_ids'] if hasattr(encoded,'keys') else encoded)
            cap=min(cfg['max_tokens'],cfg['context']-n-512)
            assert cap>0, (a,v,n)
            items[a]=dict(prompt_tokens=n,max_tokens=cap)
        data[f'v{v}']=items
    write(root/'QWEN_CPU_PREFLIGHT.json',data)
    print('Verified 40 prompt/trajectory combinations. Longest prompt:',max(r['prompt_tokens'] for group in data.values() for r in group.values()),flush=True)


if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))
