import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

name = "Qwen/Qwen2.5-0.5B-Instruct"      # base version: "Qwen/Qwen2.5-0.5B"
tokenizer = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name)

def next_token_probs(text):
    """Probability of every token in the vocabulary, right after `text`."""
    ids = tokenizer(text, return_tensors="pt")
    with torch.no_grad():
        logits = model(**ids).logits[0, -1]
    return torch.softmax(logits, dim=-1)

chat = [{"role": "user", "content": "Generate a random number between 1 and 6. Answer with the number only."}]
prompt = tokenizer.apply_chat_template(chat, tokenize=False, add_generation_prompt=True)

for p, i in zip(*next_token_probs(prompt).topk(10)):
    print(f"{p:.3f}  {tokenizer.decode(i)!r}")
