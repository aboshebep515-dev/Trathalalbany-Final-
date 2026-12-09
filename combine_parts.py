#!/usr/bin/env python3
"""Rebuild albani-full-source.zip from albani-source-part-1.zip and part-2.zip."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
parts = [Path("albani-source-part-1.zip"), Path("albani-source-part-2.zip")]
out = Path("albani-full-source.zip")
seen = set()
with ZipFile(out, "w", ZIP_DEFLATED, compresslevel=6) as merged:
    for part in parts:
        if not part.is_file():
            raise SystemExit(f"Missing required file: {part}")
        with ZipFile(part) as src:
            bad = src.testzip()
            if bad:
                raise SystemExit(f"Corrupt entry in {part}: {bad}")
            for info in src.infolist():
                if info.is_dir():
                    continue
                if info.filename in seen:
                    raise SystemExit(f"Duplicate path across parts: {info.filename}")
                seen.add(info.filename)
                merged.writestr(info, src.read(info.filename))
with ZipFile(out) as check:
    bad = check.testzip()
    if bad:
        raise SystemExit(f"Rebuilt archive failed validation: {bad}")
print(f"Created {out} with {len(seen)} files ({out.stat().st_size:,} bytes).")
