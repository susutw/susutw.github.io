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
