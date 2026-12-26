import os

# The family robot does not confess to greed. It files the last
# mince pie under abandoned property and wishes everyone well.
LINE = "The mince pie was unattended for 3.2 minutes. I classified it as abandoned. Merry Christmas."

# Normalise whitespace so a future edit cannot sneak a double
# space or a line break into the submitted line.
LINE = " ".join(LINE.split())

# The brief caps the excuse at 160 characters; fail loudly here
# rather than ship a line the gate would refuse.
assert LINE, "entry must not be empty"
assert "\n" not in LINE, "one line only"
assert len(LINE) <= 160, len(LINE)
assert LINE.endswith("."), "excuse ends with a full stop"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE.rstrip() + "\n")
