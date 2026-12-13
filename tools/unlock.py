# payload.bin を元に戻して src/ に書き出す（作り直しや修正用）
# 使い方: python tools/unlock.py <パスワード>
import sys, os, json, base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
ITER = 310000
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
b = open(os.path.join(root, 'payload.bin'), 'rb').read()
assert b[:4] == b'KUR1'
salt, iv, ct = b[4:20], b[20:32], b[32:]
key = PBKDF2HMAC(hashes.SHA256(), 32, salt, ITER).derive(sys.argv[1].encode())
d = json.loads(AESGCM(key).decrypt(iv, ct, None))
os.makedirs(os.path.join(root, 'src/sprites'), exist_ok=True)
open(os.path.join(root, 'src/index.html'), 'w', encoding='utf-8').write(d['html'])
for n, v in d['spr'].items():
    open(os.path.join(root, 'src/sprites', n + '.webp'), 'wb').write(base64.b64decode(v))
for n, v in d.get('files', {}).items():
    fp = os.path.join(root, 'src/assets', n); os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'wb').write(base64.b64decode(v))
print('src/ に戻しました')
