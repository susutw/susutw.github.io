# susutw.github.io
building my personal blog ...

## 首頁字型
首頁用 jf 粉圓 2.1 的子集 `fonts/sudosu-round.woff2`，只含頁面用到的字。粉圓以 SIL OFL 1.1 授權（全文見 `fonts/OFL.txt`），「huninn」「open huninn」「Varela」是保留字型名稱，修改版（含子集）不能沿用，所以子集改名為 sudosu round，版權與授權欄位保留。

改了 index.html 的文字後重新產生（`<字表>` 是頁面用到的所有字）：

```
pyftsubset jf-openhuninn-2.1.ttf --text-file=<字表> --flavor=woff2 \
  --output-file=fonts/sudosu-round.woff2 --layout-features='*' --name-IDs='*' --name-languages='*'
<fonttools 的 python> tools/rename_font.py fonts/sudosu-round.woff2 "sudosu round"
```

字型子集要涵蓋 `index.html` 和 `404.html` 兩頁的文字。

## 分享圖與圖示
- `images/og.png`（1200×630，分享到 LINE、Facebook、Threads 時的預覽圖）：由 `tools/og/og.html` 截圖產生，改了名字或身分要重新產生：
  `chrome-headless-shell --hide-scrollbars --force-device-scale-factor=1 --window-size=1200,630 --screenshot=$PWD/images/og.png file://$PWD/tools/og/og.html`
- `favicon.ico`（16/32/48）與 `apple-touch-icon.png`（180）：`python3 tools/make_icons.py`，從 `images/su.jpeg` 裁臉並加粗線條。放在網站根目錄，所以 /talks/、/mini-games/ 等沒有自己圖示的頁面也會用到。
- `404.html`：整個 sudosu.tw 找不到頁面時顯示。
