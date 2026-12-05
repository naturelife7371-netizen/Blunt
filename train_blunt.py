# Blunt Self-Training Script
# Hedef: 3B -> 5B -> 7B -> 10B -> ... -> 25B, yavaÅŸ ve dikkatli

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, TrainingArguments, Trainer
from datasets import load_dataset

STAGES = [1, 3, 5, 7, 10, 13, 17, 20, 25]  # milyar parametre
CURRENT = 0

BASE_MODEL = "microsoft/phi-2"  # baÅŸlangÄ±Ã§
tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL)

def train_stage(stage_b):
    print(f"=== EÄŸitim aÅŸamasÄ±: {stage_b}B parametre ===")
    model = AutoModelForCausalLM.from_pretrained(BASE_MODEL, torch_dtype=torch.float16, device_map="auto")
    # TODO: konuÅŸma verisini yÃ¼kle ve fine-tune et
    # dataset = load_dataset("your/conversation-data")
    print(f"{stage_b}B aÅŸamasÄ± tamamlandÄ±. Sonraki hedef belirleniyor...")
    return model

for stage in STAGES:
    train_stage(stage)
    print(f"Hedef ulaÅŸÄ±ldÄ±: {stage}B. Bir sonraki hedefe geÃ§iliyor...")

print("25B hedefine ulaÅŸÄ±ldÄ±. EÄŸitim durduruldu.")
