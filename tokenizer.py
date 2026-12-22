import json
import tiktoken


class BPETokenizer:
    def __init__(self, encoding_name="cl100k_base"):
        self.encoding_name = encoding_name
        self.enc = tiktoken.get_encoding(encoding_name)
        self.vocab_size = self.enc.n_vocab

    def encode(self, text: str) -> list[int]:
        """Convert text/code into BPE token IDs."""
        return self.enc.encode(text, disallowed_special=())

    def decode(self, tokens: list[int]) -> str:
        """Convert BPE token IDs back into readable text/code."""
        return self.enc.decode(tokens)

    def save(self, filepath: str):
        """Save tokenizer config so generate.py and api.py use the same encoding."""
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(
                {"type": "bpe", "encoding_name": self.encoding_name},
                f,
                indent=2,
            )

    @classmethod
    def load(cls, filepath: str):
        """Load tokenizer config."""
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
        return cls(encoding_name=data["encoding_name"])


if __name__ == "__main__":
    tok = BPETokenizer()
    sample = "def hello():\n    return 'world'"
    ids = tok.encode(sample)
    print(f"Encoding: {tok.encoding_name} | Vocab size: {tok.vocab_size:,}")
    print(f"Tokens ({len(ids)}): {ids}")
    print("Decoded:\n" + tok.decode(ids))
    tok.save("vocab.json")