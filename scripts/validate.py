#!/usr/bin/env python3
import json
import sys
from urllib.parse import urlparse

path = sys.argv[1] if len(sys.argv) > 1 else "friends.json"
with open(path, encoding="utf-8") as f:
    data = json.load(f)

errors = []
if not isinstance(data, list):
    errors.append("top level must be a JSON array")
    data = []

seen_urls = set()
for i, entry in enumerate(data):
    where = f"entry {i}"
    if not isinstance(entry, dict):
        errors.append(f"{where}: must be an object")
        continue
    extra = set(entry) - {"name", "url", "description", "avatar"}
    if extra:
        errors.append(f"{where}: unknown fields {sorted(extra)}")
    name = entry.get("name")
    if not isinstance(name, str) or not 1 <= len(name.strip()) <= 40:
        errors.append(f"{where}: name must be 1-40 characters")
    for field in ("url", "avatar"):
        value = entry.get(field)
        if field == "avatar" and value is None:
            continue
        if not isinstance(value, str) or urlparse(value).scheme != "https" or not urlparse(value).netloc:
            errors.append(f"{where}: {field} must be an https URL")
    url = entry.get("url")
    if isinstance(url, str):
        if url in seen_urls:
            errors.append(f"{where}: duplicate url {url}")
        seen_urls.add(url)
    description = entry.get("description")
    if description is not None and (not isinstance(description, str) or len(description) > 80):
        errors.append(f"{where}: description must be at most 80 characters")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"ok: {len(data)} friends")
