from pathlib import Path
import torch
from tokenizer import BPETokenizer
from model import MiniGPT

# ---------- Hyperparameters ----------
batch_size = 8
block_size = 128        # now 128 WHOLE tokens instead of 64 letters
max_iters = 500
eval_interval = 100
learning_rate = 3e-3
n_embd = 128
n_head = 4
n_layer = 4
device = "cpu"          # kept as CPU to match deployment target
# -------------------------------------

torch.manual_seed(1337)

# 1. Load all supported code/text files from data/
ALLOWED_EXTS = {".txt", ".py", ".cs", ".js", ".jsx", ".ts", ".tsx"}
data_dir = Path("data")
files = [p for p in data_dir.rglob("*") if p.suffix in ALLOWED_EXTS]

if not files:
    raise FileNotFoundError("No code or text files found in data/")

chunks = []
for f in files:
    chunks.append(f"\n# --- FILE: {f.name} ---\n" + f.read_text(encoding="utf-8", errors="ignore"))
text = "\n".join(chunks)

tokenizer = BPETokenizer(encoding_name="gpt2")  # lighter 50K vocab for CPU
tokenizer.save("vocab.json")

data = torch.tensor(tokenizer.encode(text), dtype=torch.long)
print(f"Loaded {len(files)} file(s) | {len(text):,} chars | {len(data):,} BPE tokens")
print(f"Training on device: {device}")

# 2. Split train/val (90% / 10%)
n = int(0.9 * len(data))
train_data = data[:n]
val_data = data[n:]

if len(train_data) <= block_size:
    block_size = max(8, len(train_data) - 2)
    print(f"Dataset is small — adjusted block_size to {block_size}")


def get_batch(split):
    src = train_data if split == "train" else val_data
    if len(src) <= block_size:
        src = train_data
    ix = torch.randint(len(src) - block_size, (batch_size,))
    x = torch.stack([src[i : i + block_size] for i in ix])
    y = torch.stack([src[i + 1 : i + block_size + 1] for i in ix])
    return x.to(device), y.to(device)


# 3. Initialize model and optimizer
model = MiniGPT(
    vocab_size=tokenizer.vocab_size,
    block_size=block_size,
    n_embd=n_embd,
    n_head=n_head,
    n_layer=n_layer,
).to(device)
optimizer = torch.optim.AdamW(model.parameters(), lr=learning_rate)

# 4. Training loop
for step in range(max_iters):
    if step % eval_interval == 0 or step == max_iters - 1:
        model.eval()
        with torch.no_grad():
            xb, yb = get_batch("train")
            _, train_loss = model(xb, yb)
            xv, yv = get_batch("val")
            _, val_loss = model(xv, yv)
        print(f"Step {step:4d} | train loss: {train_loss.item():.4f} | val loss: {val_loss.item():.4f}")
        model.train()

    xb, yb = get_batch("train")
    _, loss = model(xb, yb)
    optimizer.zero_grad(set_to_none=True)
    loss.backward()
    optimizer.step()

# 5. Save checkpoint (including architecture config)
checkpoint = {
    "model_state": model.state_dict(),
    "vocab_size": tokenizer.vocab_size,
    "block_size": block_size,
    "n_embd": n_embd,
    "n_head": n_head,
    "n_layer": n_layer,
}
torch.save(checkpoint, "model.pt")
print("Training complete! Saved weights to model.pt")