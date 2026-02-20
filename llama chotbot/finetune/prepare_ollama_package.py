"""
Helper to prepare a fine-tuned Hugging Face model for Ollama.
This script does not convert model formats; instead it:
- Verifies model files in the output directory
- Prints recommended next steps for converting/importing into Ollama

Ollama currently accepts model bundles (check `ollama import` in your version).
If you need a GGML conversion (llama.cpp), you must use a llama.cpp converter for your model architecture.
"""
import os
import sys

def main(model_dir):
    if not os.path.exists(model_dir):
        print('Model directory not found:', model_dir)
        sys.exit(1)
    print('Found model directory:', model_dir)
    files = os.listdir(model_dir)
    print('Files:', files)
    # Basic checks
    has_config = any(name.startswith('config') for name in files)
    has_tokenizer = any('tokenizer' in name or 'vocab' in name for name in files)
    has_pytorch = any(name.endswith('.bin') or name.endswith('.pt') for name in files)
    if not (has_config and has_tokenizer and has_pytorch):
        print('\nWarning: model directory may not contain all expected Hugging Face files.')
        print('Make sure you have config.json, tokenizer files, and pytorch_model.bin (or adapters)')
    
    print('\nNext steps to use in Ollama:')
    print('1) If Ollama supports importing HF directories for your version, run:')
    print('   ollama import', model_dir)
    print('\n2) If Ollama requires GGML/llama.cpp format, convert the model using a compatible converter:')
    print('   - Use model-specific conversion scripts (these differ by model family)')
    print('   - Example (pseudo): python convert_to_ggml.py --input', model_dir, '--output out.ggml')
    print('\n3) After conversion, register with Ollama or place the model files in the Ollama models folder as documented.')

if __name__ == '__main__':
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument('model_dir')
    args = p.parse_args()
    main(args.model_dir)
