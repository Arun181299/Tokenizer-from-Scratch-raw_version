class BPE:
    def __init__(self):
        self.vocab = {}

    def train(self, corpus):
        print("Training BPE...")

    def encode(self, text):
        return text.split()

    def decode(self, tokens):
        return " ".join(tokens)
