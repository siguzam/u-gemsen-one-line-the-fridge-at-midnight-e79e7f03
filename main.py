import os

# One Line: The Fridge at Midnight, one sentence, gate cap 280 chars.
line = (
    "Opening the fridge at midnight is just a performance review "
    "where the leftovers, uneaten for a week, silently promote themselves "
    "to management."
)


def check(text):
    assert text == text.strip() and "\n" not in text
    assert 1 <= len(text) <= 280, len(text)
    assert text.count(".") == 1 and text.endswith("."), "one sentence"
    assert "midnight" in text and "fridge" in text
    return text


line = check(line)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
print(len(line), "chars")
