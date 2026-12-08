#!/usr/bin/env python3
import json
import os
import re
import sys
from urllib.parse import urlparse

fields = {}
for label, value in re.findall(r"^### (.+)\n\n(.+)$", os.environ["ISSUE_BODY"], re.M):
    fields[label.strip()] = value.strip()

entry = {}
for label, key in [("名称", "name"), ("链接", "url"), ("介绍", "description"), ("头像", "avatar")]:
    value = fields.get(label, "")
    if value and value != "_No response_":
        entry[key] = value

name = entry.get("name", "")
if not 1 <= len(name) <= 40:
    sys.exit("名称需为 1-40 字")
for key in ("url", "avatar"):
    if key in entry and urlparse(entry[key]).scheme != "https":
        sys.exit(f"{key} 必须是 https 链接")
if "url" not in entry:
    sys.exit("缺链接")
if len(entry.get("description", "")) > 80:
    sys.exit("介绍超过 80 字")

with open("friends.json", encoding="utf-8") as f:
    friends = json.load(f)
if any(friend["url"] == entry["url"] for friend in friends):
    sys.exit("链接已存在")
friends.append(dict(sorted(entry.items())))
with open("friends.json", "w", encoding="utf-8") as f:
    json.dump(friends, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(f"added {name}")
