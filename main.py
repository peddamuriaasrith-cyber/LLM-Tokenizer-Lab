import warnings
from transformers import AutoTokenizer

warnings.filterwarnings("ignore")


sentence = "Hello world!"

tokenizer = AutoTokenizer.from_pretrained("bert-base-cased")

token_ids = tokenizer(sentence).input_ids

print(token_ids)

for token_id in token_ids:
    print(tokenizer.decode(token_id))

    colors = [
    '102;194;165',
    '252;141;98',
    '141;160;203',
    '231;138;195',
    '166;216;84',
    '255;217;47'
]


def show_tokens(sentence: str, tokenizer_name: str):

    tokenizer = AutoTokenizer.from_pretrained(tokenizer_name)

    token_ids = tokenizer(sentence).input_ids

    print(f"Vocabulary Length: {len(tokenizer)}")

    for idx, token in enumerate(token_ids):

        print(
            f'\x1b[0;30;48;2;{colors[idx % len(colors)]}m'
            + tokenizer.decode(token)
            + '\x1b[0m',
            end=' '
        )

    print()

text = """
English and CAPITALIZATION
🎵 鸟
show_tokens False None elif == >= else: two tabs:"    " Three tabs: "       "
12.0*50=600
"""
print("\nBERT Base Cased\n")

show_tokens(text, "bert-base-cased")

print("\nGPT-4\n")
show_tokens(text, "Xenova/gpt-4")

print("\nGPT2\n")
show_tokens(text, "gpt2")

print("\nFlan-T5\n")
show_tokens(text, "google/flan-t5-small")

print("\nStarcoder2\n")
show_tokens(text, "bigcode/starcoder2-15b")

print("\nPhi-3\n")
show_tokens(text, "microsoft/Phi-3-mini-4k-instruct")

print("\nQwen2\n")
show_tokens(text, "Qwen/Qwen2-VL-7B-Instruct")