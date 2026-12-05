import os

os.umask(0o022)

TAGLINE = "Nightshift counts every x402 agent payment on-chain \u2014 and publishes its corrections too."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
os.chmod(out_dir, 0o755)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(TAGLINE)
os.chmod(path, 0o644)
