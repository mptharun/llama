"""
Simple LoRA fine-tuning script (Hugging Face + PEFT)
Usage (example):
python train_lora.py \
  --model_name_or_path <base-model> \
  --dataset_file finetune/sample_data.jsonl \
  --output_dir models/finetuned-ollama \
  --per_device_train_batch_size 4 \
  --num_train_epochs 3

Notes:
- Use a compatible base model (check license). On CPU this will be slow. GPU is recommended.
- After training, you'll find the fine-tuned model in `--output_dir`.
- Packaging for Ollama may require converting model files to a format Ollama accepts; see README below.
"""
import argparse
import os
from datasets import load_dataset
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    Trainer,
    TrainingArguments,
    DataCollatorForLanguageModeling,
)
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
import torch


def parse_args():
    parser = argparse.ArgumentParser(description="LoRA fine-tuning script")
    parser.add_argument("--model_name_or_path", type=str, required=True)
    parser.add_argument("--dataset_file", type=str, default="finetune/sample_data.jsonl")
    parser.add_argument("--output_dir", type=str, default="models/finetuned-ollama")
    parser.add_argument("--per_device_train_batch_size", type=int, default=4)
    parser.add_argument("--num_train_epochs", type=int, default=3)
    parser.add_argument("--learning_rate", type=float, default=2e-4)
    parser.add_argument("--fp16", action="store_true")
    return parser.parse_args()


def format_prompt(example):
    # Simple instruction -> response formatting
    instruction = example.get("instruction", "")
    inp = example.get("input", "")
    output = example.get("output", "")
    prompt = f"Instruction: {instruction}\nInput: {inp}\n\nResponse: {output}"
    return prompt


def main():
    args = parse_args()

    print("Loading dataset:", args.dataset_file)
    ds = load_dataset("json", data_files=args.dataset_file, split="train")

    print("Using model:", args.model_name_or_path)
    tokenizer = AutoTokenizer.from_pretrained(args.model_name_or_path, use_fast=False)
    if tokenizer.pad_token is None:
        tokenizer.add_special_tokens({'pad_token': '<|pad|>'})

    def preprocess(example):
        text = format_prompt(example)
        return tokenizer(text, truncation=True, max_length=512)

    tokenized = ds.map(preprocess, remove_columns=ds.column_names)

    # Use a simple data collator
    data_collator = DataCollatorForLanguageModeling(tokenizer=tokenizer, mlm=False)

    # Load base model
    model = AutoModelForCausalLM.from_pretrained(
        args.model_name_or_path,
        torch_dtype=torch.float16 if args.fp16 else torch.float32,
    )

    # Prepare model for k-bit training if using bitsandbytes (optional)
    try:
        model = prepare_model_for_kbit_training(model)
    except Exception:
        pass

    # Configure LoRA
    lora_config = LoraConfig(
        r=8,
        lora_alpha=32,
        target_modules=["q_proj", "v_proj"],
        lora_dropout=0.05,
        bias="none",
        task_type="CAUSAL_LM",
    )

    model = get_peft_model(model, lora_config)

    training_args = TrainingArguments(
        output_dir=args.output_dir,
        per_device_train_batch_size=args.per_device_train_batch_size,
        num_train_epochs=args.num_train_epochs,
        learning_rate=args.learning_rate,
        logging_steps=10,
        save_total_limit=2,
        fp16=args.fp16,
        remove_unused_columns=False,
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=tokenized,
        data_collator=data_collator,
    )

    trainer.train()
    print("Saving model to:", args.output_dir)
    model.save_pretrained(args.output_dir)
    tokenizer.save_pretrained(args.output_dir)

    print("Done. Fine-tuned model available at:", args.output_dir)


if __name__ == '__main__':
    main()
