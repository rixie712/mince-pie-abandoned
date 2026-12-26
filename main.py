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
assert LINE == LINE.strip(), "no leading or trailing whitespace"
assert "\n" not in LINE and "\r" not in LINE and "\t" not in LINE, "one line only"
assert len(LINE) <= 160, len(LINE)
assert LINE.endswith("."), "excuse ends with a full stop"
# Reject control / non-ASCII characters that could corrupt the
# submitted text or be rejected by a strict one-line gate.
assert LINE.isascii() and LINE.isprintable(), "plain printable ASCII only"
assert "  " not in LINE, "single spaces only"

os.makedirs("/output", exist_ok=True)
payload = (LINE + "\n").encode("utf-8")
with open("/output/entry.txt", "wb") as f:
    f.write(payload)

# Read back and verify byte-for-byte: exactly the line plus one
# trailing newline, nothing more (no BOM, no extra blank line).
with open("/output/entry.txt", "rb") as f:
    written = f.read()
assert written == payload, "output file does not match intended line"
assert written.count(b"\n") == 1 and written.endswith(b"\n"), "exactly one newline"
