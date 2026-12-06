# -*- coding: utf-8 -*-
"""把官网 index.html 从 v1.1.58 的旧文案换成 v2.0.0 十平台版。

新版整页文件放在 CDN 上，这里只做三件事：
1. 校验当前 index.html 是不是预期的旧版（否则拒绝改）；
2. 下载新版，sha256 必须完全一致才写盘；
3. 写回 index.html。

任何一步不符就退出，绝不把半个文件写进仓库。
"""
import hashlib
import os
import sys
import urllib.request

URL = "https://aka.doubaocdn.com/s/xXqziaFK4f"
ORIG_SHA = "1aa2c035fc5023959d96b32cd2ae4be1fb46060b3ddfdc6330891e4592f74c12"
NEW_SHA = "059950073559c60e04dad2bd334c0c72136f77069be6b5fd20abf0031aac8003"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = os.path.join(ROOT, "index.html")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    with open(PAGE, "rb") as f:
        cur = f.read()
    digest = sha(cur)
    if digest == NEW_SHA:
        print("already patched, nothing to do")
        return 0
    if digest != ORIG_SHA:
        print("index.html 与预期不一致，拒绝修改：%s" % digest)
        return 1
    with urllib.request.urlopen(URL, timeout=120) as resp:
        data = resp.read()
    if sha(data) != NEW_SHA:
        print("下载内容校验失败（%d 字节），未写入" % len(data))
        return 1
    with open(PAGE, "wb") as f:
        f.write(data)
    print("patched ok, %d bytes" % len(data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
