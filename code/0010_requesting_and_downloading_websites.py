#!/usr/bin/env python3
from pathlib import Path
import webbrowser
import requests

url = 'https://example.com'
cwd = Path.cwd() / 'web-pages' / 'example.html'
cwd.parent.mkdir(parents=True, exist_ok=True)

res = requests.get(url, timeout=50)
print('~ requests code: %d ~' % (res.status_code))
if res.status_code == 200:
    cwd.write_bytes(res.content)
else:
    cwd.write_text('[ERROR] : %d' % (res.status_code))

path_as_uri = cwd.as_uri()
webbrowser.open(path_as_uri)

# folder = Path.cwd() / 'python-docs'
# folder.mkdir(parents=True, exist_ok=True)
#
# to_download = ['pathlib', 'subprocess', 'webbrowser', 'nope']
# saved = []
# url = 'https://docs.python.org/3/library/%s.html'
#
# for name in to_download:
#     visit = url % (name)
#     page = requests.get(visit, timeout=50)
#     if page.status_code != 200:
#         print('skipped %s error code %d' % (name, page.status_code))
#         continue
#
#     mentions = page.text.count(name)
#     path = folder / ('%s.html' % (name))
#     path.write_bytes(page.content)
#     saved.append(path)
