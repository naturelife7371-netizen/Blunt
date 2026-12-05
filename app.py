import spaces
import gradio as gr
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

# Starting point: 1B-class small model (Blunt will grow toward 25B over time)
MODEL_NAME = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, trust_remote_code=True)
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    torch_dtype=torch.float16,
    trust_remote_code=True,
)
model.eval()

SYSTEM_PROMPT = """You are Blunt, a raw and unfiltered AI assistant.
You speak English and Turkish. You are good at coding.
You learn from conversations and improve over time.
Be direct, clear, and helpful."""


@spaces.GPU(duration=120)
def respond(message, history):
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for msg in history:
        if isinstance(msg, dict):
            role = msg.get("role")
            content = msg.get("content", "")
            if role in ("user", "assistant") and content:
                messages.append({"role": role, "content": content})
        elif isinstance(msg, (list, tuple)) and len(msg) == 2:
            user_msg, assistant_msg = msg
            if user_msg:
                messages.append({"role": "user", "content": user_msg})
            if assistant_msg:
                messages.append({"role": "assistant", "content": assistant_msg})
    messages.append({"role": "user", "content": message})

    prompt = None
    if hasattr(tokenizer, "apply_chat_template") and tokenizer.chat_template:
        try:
            prompt = tokenizer.apply_chat_template(
                messages, tokenize=False, add_generation_prompt=True
            )
        except Exception:
            prompt = None

    if not prompt:
        lines = [SYSTEM_PROMPT, ""]
        for m in messages[1:]:
            role = "User" if m["role"] == "user" else "Assistant"
            lines.append(f"{role}: {m['content']}")
        lines.append("Assistant:")
        prompt = "\n".join(lines)

    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=256,
            do_sample=True,
            temperature=0.7,
            top_p=0.9,
            pad_token_id=tokenizer.pad_token_id,
            eos_token_id=tokenizer.eos_token_id,
        )

    generated = outputs[0][inputs["input_ids"].shape[-1]:]
    reply = tokenizer.decode(generated, skip_special_tokens=True).strip()
    return reply or "(empty response)"


demo = gr.ChatInterface(
    fn=respond,
    title="Blunt",
    description="Raw, self-improving AI (starting at ~1B). Learns slowly from conversations. English & Turkish. Coding-focused.",
)

if __name__ == "__main__":
    demo.launch()
