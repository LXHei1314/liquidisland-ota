#!/usr/bin/env python3
"""
LiquidIsland OTA 打包脚本
用法: python3 encrypt_apk.py <输入.apk> <版本号>
输出: <输入>.enc + 打印 sha256/size，并更新 update.json
"""
import sys, os, json, hashlib
from Crypto.Cipher import AES

# 密钥由口令派生（32 字节，AES-256），App 端 SO 里存同样的派生值
PASSPHRASE = b"LXH-LiquidIsland-OTA-2026"
KEY = hashlib.sha256(PASSPHRASE).digest()
KEY_HEX = KEY.hex()

def encrypt(in_path, out_path):
    with open(in_path, 'rb') as f:
        data = f.read()
    cipher = AES.new(KEY, AES.MODE_GCM)
    ct, tag = cipher.encrypt_and_digest(data)
    # 布局: nonce(16) + tag(16) + ciphertext
    out = cipher.nonce + tag + ct
    with open(out_path, 'wb') as f:
        f.write(out)
    return out

if __name__ == '__main__':
    apk = sys.argv[1]
    ver = sys.argv[2]
    enc = apk + '.enc'
    out = encrypt(apk, enc)
    sha = hashlib.sha256(out).hexdigest()
    size = len(out)
    print(f"KEY_HEX={KEY_HEX}")
    print(f"enc={enc}")
    print(f"sha256={sha}")
    print(f"size={size}")
