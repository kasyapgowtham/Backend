import torch
from tokenizer import CharTokenizer
from model import MiniGPT

device = "cuda" if torch.cuda.is_available() else "cpu"

# 1. Load tokenizer and trained model checkpoint
tokenizer = CharTokenizer.load("vocab.json")
checkpoint = torch.load("model.pt", map_location=device)

model = MiniGPT(
    vocab_size=checkpoint["vocab_size"],
    block_size=checkpoint["block_size"],
).to(device)
model.load_state_dict(checkpoint["model_state"])
model.eval()

# 2. Prompt loop
print("MiniGPT loaded! Type a starting prompt (or 'exit' to quit).")
while True:
    prompt = input("\nPrompt > ")
    if prompt.strip().lower() == "exit":
        break

    if not prompt:
        idx = torch.zeros((1, 1), dtype=torch.long, device=device)
    else:
        encoded = tokenizer.encode(prompt)
        if not encoded:
            print("(None of those characters are in vocab.json yet — starting blank.)")
            idx = torch.zeros((1, 1), dtype=torch.long, device=device)
        else:
            idx = torch.tensor([encoded], dtype=torch.long, device=device)

    out = model.generate(idx, max_new_tokens=200, temperature=0.8)
    print("\n--- Generated Output ---")
    print(tokenizer.decode(out[0].tolist()))