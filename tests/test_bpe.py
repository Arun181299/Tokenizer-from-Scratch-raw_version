from tokenizer.models.bpe import BPE

def test_encode_decode():
    bpe = BPE()
    text = "hello world"
    tokens = bpe.encode(text)
    decoded = bpe.decode(tokens)
    assert decoded == text
