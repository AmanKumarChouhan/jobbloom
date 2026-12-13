"""Run JobBloom's opt-in Job Alert companion. First use downloads a verified release."""

import hashlib
from pathlib import Path
import subprocess
import sys
from tempfile import NamedTemporaryFile
import urllib.request

REVISION = "fdca373e57baea80aebeb22ed9ecb1439efde46e"
SOURCE = f"https://raw.githubusercontent.com/perryvegehan/job-alert/{REVISION}/"
CHECKSUMS = {
    "job_alert.py": "ae2f6a8e015772f6e5626675e5117200b51d63a330fd9cb0860c70b5e6099a54",
    "companies.json": "11cf1d02bf10e6e29cd5b002b9d06b17240f1398f0006614be0a42816cb56931",
}


def main():
    folder = Path(__file__).resolve().parents[1] / ".job-alert-companion" / REVISION
    folder.mkdir(parents=True, exist_ok=True)
    for name, digest in CHECKSUMS.items():
        target = folder / name
        if target.exists() and hashlib.sha256(target.read_bytes()).hexdigest() == digest:
            continue
        with urllib.request.urlopen(SOURCE + name, timeout=30) as response:
            data = response.read(2_000_000)
        if hashlib.sha256(data).hexdigest() != digest:
            sys.exit(f"Checksum mismatch for {name}.")
        with NamedTemporaryFile(dir=folder, delete=False) as staging:
            staging.write(data)
        Path(staging.name).replace(target)
    return subprocess.run([sys.executable, str(folder / "job_alert.py"), *sys.argv[1:]]).returncode


if __name__ == "__main__":
    sys.exit(main())
