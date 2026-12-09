import os

SENTENCE = "When a fix changes nothing, force a deliberate error on the edited line before writing more code, immediately proving you are not debugging a stale build, cache, or wrong process."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
target = os.path.join(out_dir, "entry.txt")
with open(target, "w", encoding="utf-8") as f:
    f.write(SENTENCE)
os.chmod(target, 0o644)

# Round-trip check: the file on disk must be exactly the sentence,
# pure ASCII and 1-200 characters, or the run fails loudly.
with open(target, "r", encoding="utf-8") as f:
    written = f.read()
assert written == SENTENCE, "entry.txt does not match the sentence"
assert written.isascii() and 1 <= len(written) <= 200, "entry out of gate"
