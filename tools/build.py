# src/ のアプリと絵を暗号化して payload.bin を作る
# 使い方: python tools/build.py <パスワード>
import sys, os, json, base64, secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
ITER = 310000
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pw = sys.argv[1].encode()
html = open(os.path.join(root, 'src/index.html'), encoding='utf-8').read()
spr = {}
d = os.path.join(root, 'src/sprites')
for f in sorted(os.listdir(d)):
    if f.endswith('.webp'):
        spr[f[:-5]] = base64.b64encode(open(os.path.join(d, f), 'rb').read()).decode()
# assets/ 以下の素材（背景・食べ物など）もいっしょに入れる
files = {}
ad = os.path.join(root, 'src/assets')
for dp, _, fs in os.walk(ad):
    for f in sorted(fs):
        fp = os.path.join(dp, f)
        files[os.path.relpath(fp, ad).replace(os.sep, '/')] = base64.b64encode(open(fp, 'rb').read()).decode()
data = json.dumps({'html': html, 'spr': spr, 'files': files}).encode()
# salt は前回の payload.bin のものを使い回す（スマホに記憶した鍵がそのまま使えるように）
old = os.path.join(root, 'payload.bin')
salt = open(old, 'rb').read()[4:20] if os.path.exists(old) else secrets.token_bytes(16)
iv = secrets.token_bytes(12)
key = PBKDF2HMAC(hashes.SHA256(), 32, salt, ITER).derive(pw)
if os.path.exists(old):
    b = open(old, 'rb').read()
    AESGCM(key).decrypt(b[20:32], b[32:], None)  # パスワード違いならここで止まる
ct = AESGCM(key).encrypt(iv, data, None)
open(os.path.join(root, 'payload.bin'), 'wb').write(b'KUR1' + salt + iv + ct)
print('payload.bin', len(ct), 'bytes,', len(spr), 'sprites,', len(files), 'assets')
