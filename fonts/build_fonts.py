"""미무비 홈 글꼴 부분 집합 만들기 (OFL 1.1).
- Pretendard Variable(예약 글꼴 이름 'Pretendard') -> 이름을 'MMB Sans'로 바꾼 파생본, wght 300~700
- Noto Serif KR(variable) -> 'MMB Serif', wght 400~700
사용: python build_fonts.py <index.html> <PretendardVariable.ttf> <NotoSerifKR[wght].ttf> <출력폴더> [<명조로 쓰는 글자>]
글을 바꾸면 이 스크립트를 다시 돌려 글자를 다시 담는다(빠진 글자는 시스템 글꼴로 보임).
"""
import sys, html, re
from fontTools.ttLib import TTFont
from fontTools import subset
from fontTools.varLib import instancer

src, pv, ns, out = sys.argv[1:5]
import os
serif_text = sys.argv[5] if len(sys.argv) > 5 else open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'serif_chars.txt'), encoding='utf-8').read()  # 명조로 쓰는 글자(h1·로고·가격 한자·See you soon·바닥글 이름). 바꾸면 이 파일도 고친다
text = html.unescape(open(src, encoding='utf-8').read())
ascii_ = ''.join(chr(c) for c in range(0x20, 0x7f))
extra = '·…‘’“”–—•※→←↑↓○●□■△▲▽▼◇◆★☆♡♥✓✔×₩、。「」『』（）〈〉《》〔〕 '
sans_chars = ''.join(sorted(set(c for c in text if ord(c) >= 0x20) | set(ascii_) | set(extra)))
serif_chars = ''.join(sorted(set(serif_text) | set(' .,?!·')))

def build(path, chars, rng, fam, outname):
    f = TTFont(path, lazy=False)
    opts = subset.Options(); opts.flavor = 'woff2'; opts.layout_features = ['*']; opts.name_IDs = ['*']; opts.notdef_outline = True
    s = subset.Subsetter(opts); s.populate(text=chars); s.subset(f)
    f = instancer.instantiateVariableFont(f, {'wght': rng})
    for rec in f['name'].names:
        if rec.nameID not in (0, 7, 8, 9, 10, 11, 12, 13, 14):  # 저작권·상표·제작자·설명·URL·라이선스는 그대로
            v = rec.toUnicode()
            for old in ('Pretendard Variable', 'Pretendard', 'Noto Serif KR', 'NotoSerifKR'):
                v = v.replace(old, fam).replace(old.replace(' ', ''), fam.replace(' ', ''))
            rec.string = v
    f.flavor = 'woff2'; f.save(outname)
    print(outname, len(chars))

build(pv, sans_chars, (300, 700), 'MMB Sans', out + '/mmb-sans.woff2')
build(ns, serif_chars, (400, 700), 'MMB Serif', out + '/mmb-serif.woff2')
