"""Load KEY=value lines from a private .env file into the environment (stdlib, no extra package).

Looks in OPENWORKS_ENV_FILE, then $OPENWORKS_DATA/.env, then ~/openworks-data/.env.
Real environment variables always win. Keep this file OUTSIDE the repo - it holds API secrets.
"""
import os
from pathlib import Path


def load():
    cands = [os.environ.get("OPENWORKS_ENV_FILE"),
             os.environ.get("OPENWORKS_DATA") and str(Path(os.environ["OPENWORKS_DATA"]) / ".env"),
             str(Path.home() / "openworks-data" / ".env")]
    for c in cands:
        if c and Path(c).is_file():
            for line in Path(c).read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))
            return c
    return None
