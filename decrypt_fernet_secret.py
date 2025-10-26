# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "cryptography",
#     "kubernetes",
#     "psycopg",
#     "rich",
# ]
# ///

# decrypt_auth_state.py
import base64
# import psycopg2   # or sqlite3 if you use sqlite
from cryptography.fernet import Fernet

from rich.prompt import Prompt
from rich.console import Console

console = Console()

# JupyterHub accepts either hex or base64; convert to the Fernet urlsafe base64 key:
def make_fernet_key(k):
    # try hex
    try:
        raw = bytes.fromhex(k)
        print('loaded hex fernet key')
    except ValueError:
        # try base64 (already urlsafe_b64)
        try:
            raw = base64.urlsafe_b64decode(k)
            print('loaded base64 fernet key')
        except Exception:
            raise SystemExit("JUPYTERHUB_CRYPT_KEY must be hex or base64-encoded 32 bytes.")
    # Fernet key must be urlsafe_base64(32 bytes)
    return base64.urlsafe_b64encode(raw)

raw_key = Prompt.ask("Enter the raw key from jupyterhub (hub.config.CryptKeeper.keys)")


fernet_key = make_fernet_key(raw_key)  # use the first key (what Hub uses to write)
f = Fernet(fernet_key)

# # --- open DB and fetch the auth_state for user ---
# conn = psycopg2.connect(DB_DSN)
# cur = conn.cursor()
# cur.execute("SELECT auth_state FROM users WHERE name = %s", (USERNAME,))
# row = cur.fetchone()
# if not row or row[0] is None:
#     print("No auth_state stored for user", USERNAME)
#     sys.exit(0)
#
# enc = row[0]

db_url = Prompt.ask("Enter the URL for postgresql")
username = Prompt.ask("Enter the username")
import psycopg

# Connect to an existing database
with psycopg.connect(db_url) as conn:

    # Open a cursor to perform database operations
    with conn.cursor() as cur:
        cur.execute("SELECT encrypted_auth_state FROM users where name = %s", (username,))

        enc_bytes = cur.fetchone()[0]
        # print(cur.fetchone())


# enc = Prompt.ask("Enter the encrypted value from the JupyterHub users.encrypted_auth_state field")

# enc_bytes = bytes.fromhex(enc)

# enc might already be bytes or a string; make bytes
# if isinstance(enc, str):
#     enc_bytes = enc.encode()
# else:
#     enc_bytes = enc

# JupyterHub stores the encrypted blob as the bytes produced by Fernet, usually base64-encoded text.
# If it's a textual base64 wrapper, Fernet.decrypt will accept it as-is (bytes)
with console.status("Decrypting..."):
    try:
        plain = f.decrypt(enc_bytes)
    except Exception as e:
        raise SystemExit("Decryption failed: " + str(e))

# The decrypted payload is JSON (or pickled JSON); print safely (redact tokens if printing)
import json
payload = json.loads(plain.decode())

from rich.pretty import pprint
pprint(payload)

print("Decrypted auth_state keys:", list(payload.keys()))
print("Full auth_state (redact tokens!):")
for k,v in payload.items():
    if 'token' in k.lower() or 'access' in k.lower() or 'refresh' in k.lower():
        print(f"  {k}: <REDACTED: length {len(str(v))}>")
    else:
        print(f"  {k}: {v}")

