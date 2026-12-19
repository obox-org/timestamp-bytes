#!/usr/bin/env python3
"""Build script to package this obox user extension into a .oix archive."""

from __future__ import annotations

import json
import os
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IGNORED = {".git", ".github", "dist-oix", "node_modules", "scripts", "__pycache__", ".gitignore", "README.md"}


def main() -> None:
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    ext_id = str(manifest["id"]).strip()
    author = str(manifest["author"]).strip()
    version = str(manifest.get("version", "1.0.0")).strip()
    if author.lower() == "obox" or ext_id.lower().endswith(".obox"):
        raise SystemExit("Refused: system extensions cannot be packaged as .oix")

    out_dir = ROOT / "dist-oix"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"{ext_id}-{version}.oix"
    count = 0

    with zipfile.ZipFile(out_file, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for root, dirs, files in os.walk(ROOT):
            dirs[:] = [d for d in dirs if not d.startswith(".") and d not in IGNORED]
            for fname in sorted(files):
                if fname.startswith(".") or (Path(root) == ROOT and fname in IGNORED):
                    continue
                full = Path(root) / fname
                zf.write(full, full.relative_to(ROOT).as_posix())
                count += 1

    print(f"[oix] Packed {ext_id} ({count} files) -> {out_file.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
