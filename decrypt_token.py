# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "cryptography",
#     "kubernetes",
#     "psycopg",
#     "rich",
# ]
# ///


from rich.prompt import Prompt

from rich.pretty import pprint
from datetime import datetime, timezone

import sys

import base64
import json

if len(sys.argv) > 1:
    payload = sys.argv[1].split('.')[1]
else:
    payload = sys.stdin.read()

parts = payload.split('.')
print(len(parts), "parts")

def convert_timestamps(d):
    for key, value in d.items():
        if isinstance(value, int) and value > 1_000_000:
            dt = datetime.fromtimestamp(value).astimezone()
            d[key] = {"orig": value, "tst": dt.isoformat()}


if len(parts) != 3:
    print(f"→ Not a JWT (no 3-part structure). Contains {len(parts)}.")

for i, part in enumerate(parts):
    try:
        data = base64.urlsafe_b64decode(part + '==')
        printable =  data[:50].isascii()
        print(f"Part {i}: {len(data)} bytes, printable? {printable}")
        if printable:
            try:
                pprint(data)
                token = json.loads(data)
                convert_timestamps(token)
                pprint(token)
            except Exception:
                print("JSON Deocde failed")
            
    except Exception as e:
        print(f"Part {i}: decode error -> {e}")

# print(json.dumps(, indent=2))
# token = json.loads(base64.urlsafe_b64decode(payload + '=='))
# pprint(token)

