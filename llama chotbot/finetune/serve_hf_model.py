"""
Lightweight Hugging Face model serving wrapper.
- Loads a local HF-compatible model from a directory (e.g. models/finetuned-ollama)
- Exposes a simple /api/generate endpoint similar to Ollama for easy integration

Usage:
python finetune/serve_hf_model.py --model_dir models/finetuned-ollama --port 7861

This server is intentionally small and synchronous; for production use consider FastAPI + Uvicorn + batching.
"""
import argparse
import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
import torch

app = FastAPI()

class GenRequest(BaseModel):
    model: str = None
    prompt: str
    stream: bool = False
    temperature: float = 0.7
    num_predict: int = 128

_model = None
_pipe = None
_tokenizer = None

@app.on_event("startup")
def load_model_on_startup():
    global _model, _pipe, _tokenizer, ARGS
    model_dir = ARGS.model_dir
    try:
        _tokenizer = AutoTokenizer.from_pretrained(model_dir, use_fast=False)
        _model = AutoModelForCausalLM.from_pretrained(model_dir)
        device = 0 if torch.cuda.is_available() else -1
        _pipe = pipeline("text-generation", model=_model, tokenizer=_tokenizer, device=device)
        print("Loaded HF model from:", model_dir)
    except Exception as e:
        print("Failed to load model:", str(e))

@app.post('/api/generate')
def generate(req: GenRequest):
    if _pipe is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    prompt = req.prompt
    try:
        outputs = _pipe(prompt, max_length=req.num_predict, do_sample=True, temperature=req.temperature, num_return_sequences=1)
        text = outputs[0]['generated_text']
        return {"response": text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get('/api/health')
def health():
    return {"status":"ok","model_dir":ARGS.model_dir if hasattr(ARGS,'model_dir') else None}

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--model_dir', type=str, default='models/finetuned-ollama')
    parser.add_argument('--port', type=int, default=7861)
    ARGS = parser.parse_args()
    uvicorn.run(app, host='127.0.0.1', port=ARGS.port)
