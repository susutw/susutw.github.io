# susutw.github.io
building my personal blog ...

## 首頁字型
首頁用 jf 粉圓（OFL）的子集 `fonts/huninn-subset.woff2`，只含頁面用到的字。改了 index.html 的文字後重新產生：

```
pyftsubset jf-openhuninn-2.1.ttf --text-file=<頁面用到的字> --flavor=woff2 --output-file=fonts/huninn-subset.woff2 --layout-features='*'
```
