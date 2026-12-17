import os

# The defence rests: stocking placement is destiny.
excuse = (
    "I ate the last cookie because Grandma left it by my stocking, "
    "and in this house that's legally a gift from Santa."
)

assert len(excuse) <= 120, f"excuse is {len(excuse)} chars, cap is 120"
destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(destination, exist_ok=True)
with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as out:
    out.write(excuse + "\n")
