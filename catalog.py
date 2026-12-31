#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Build the project index from one JSON record per model. No network access."""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
FIELDS = set("name repo weights format storage summary memory result".split())
REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*/[A-Za-z0-9][A-Za-z0-9_.-]*")


def entries(folder):
    records = []
    used = set()
    for path in sorted(folder.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or set(data) != FIELDS:
            raise ValueError(f"{path.name} must have exactly {sorted(FIELDS)}")
        for k, value in data.items():
            if type(value) is not str or not value.strip() or any(c in value for c in "|<>\n\r[]"):
                raise ValueError(f"{path.name} needs plain single-line text in {k}")
        for k in ("repo", "weights"):
            if not REPO.fullmatch(data[k]):
                raise ValueError(f"{path.name} needs owner/repository for {k}")
        for k in ("repo", "name", "weights"):
            identity = (k, data[k].casefold())
            if identity in used:
                raise ValueError(f"{path.name} duplicates {k}")
            used.add(identity)
        records.append(data)
    if not records:
        raise ValueError("Add a record to models/")
    return sorted(records, key=lambda d: d["name"].casefold())


def render(records):
    lines = [
        "# ModelLab",
        "",
        "Run larger language models locally on Apple silicon. Pick a model below to get its Mac launcher, download the weights or see the measurements behind it.",
        "",
        "| Model and setup | Format | Text weights | Downloads and tests |",
        "| --- | --- | ---: | --- |",
    ]
    details = []
    for r in records:
        gh = "https://github.com/" + r["repo"]
        hf = "https://huggingface.co/" + r["weights"]
        lines.append(
            f'| [{r["name"]}]({gh}) | {r["format"]} | {r["storage"]} | '
            f'[Weights]({hf}) · [Results]({gh}/blob/main/RESULTS.md) · '
            f'[Test your Mac]({gh}/blob/main/CONTRIBUTING.md) |'
        )
        details.extend([
            f'## [{r["name"]}]({gh})', "", r["summary"], "",
            r["memory"], "", r["result"], "",
            f'[Install]({gh}#install) · [Releases]({gh}/releases) · [Issues]({gh}/issues)', "",
        ])
    lines.extend([
        "",
        "File sizes exclude optional drafts. GB uses decimal units and GiB uses powers of two. "
        "The measurements below come from a 24 GB M5 MacBook Air. The projects use different workloads, so their token rates cannot be ranked directly.",
        "",
        *details,
        "## Help test a model", "",
        "We especially need reports from 16 GB and 24 GB Macs. Every M-series Mac is welcome. "
        "Use the test link for your model, review the local report and share only what you choose. "
        "A failed start helps establish the limits too.",
        "",
        "Each model has its own repository, release history and issue tracker. "
        "ModelLab is the index. [Add a model](CONTRIBUTING.md) · [Catalog license](LICENSE)",
    ])
    return "\n".join(lines)+"\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate without writing.")
    args = parser.parse_args()
    rows = entries(ROOT/"models")
    expected = render(rows)
    path = ROOT/"README.md"
    if args.check:
        if not path.exists() or path.read_text(encoding="utf-8") != expected:
            raise SystemExit("Index changed. Run python3 catalog.py to update README.md.")
    else:
        path.write_text(expected,encoding="utf-8")
    print(f"Verified {len(rows)} catalog entries.")


if __name__ == "__main__":
    main()
