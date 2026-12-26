#!/usr/bin/env python3
"""Merges a language repo catalog update payload into `catalog.json` safely."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def merge_entry(catalog_path: Path, entry_path: Path) -> None:
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    entry = json.loads(entry_path.read_text(encoding="utf-8"))

    langs = catalog.get("languages", [])
    replaced = False
    for idx, existing in enumerate(langs):
        if existing.get("language_id") == entry.get("language_id"):
            langs[idx] = entry
            replaced = True
            break
    if not replaced:
        langs.append(entry)

    catalog["languages"] = langs
    catalog["catalog_version"] = int(catalog.get("catalog_version", 1)) + 1
    catalog["updated_at_utc"] = datetime.now(timezone.utc).isoformat()
    catalog_path.write_text(
        json.dumps(catalog, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--catalog", default="catalog.json")
    parser.add_argument("--entry", required=True)
    args = parser.parse_args()
    merge_entry(Path(args.catalog), Path(args.entry))


if __name__ == "__main__":
    main()
