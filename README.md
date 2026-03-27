# Tokenizer From Scratch

## Features
- BPE
- WordPiece
- Unigram LM

## Installation
pip install -r requirements.txt

##  Usage
```python
from tokenizer.models.bpe import BPE

bpe = BPE()
bpe.train(["hello world"])
print(bpe.encode("hello world"))
