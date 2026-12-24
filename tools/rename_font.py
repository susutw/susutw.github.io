"""把子集字型的名稱改成不含 OFL 保留名稱（huninn、Varela）的新名字，保留版權與授權欄位。"""
import sys
from fontTools.ttLib import TTFont
path, family = sys.argv[1], sys.argv[2]
f = TTFont(path)
ps = family.title().replace(' ', '') + '-Regular'
for rec in f['name'].names:
    if rec.nameID in (1, 16, 21):
        rec.string = family
    elif rec.nameID in (4, 18):
        rec.string = family + ' Regular'
    elif rec.nameID == 3:
        rec.string = ps + ';subset'
    elif rec.nameID == 6:
        rec.string = ps
    elif rec.nameID in (17, 22):
        rec.string = 'Regular'
f.save(path)
for rec in f['name'].names:
    if rec.platformID == 3:
        print(rec.nameID, str(rec)[:90])
