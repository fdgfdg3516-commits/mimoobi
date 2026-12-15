mmb-sans.woff2  = Pretendard Variable (c) Kil Hyung-jin, SIL OFL 1.1. Subset of glyphs used on this page, renamed 'MMB Sans' because 'Pretendard' is a Reserved Font Name, wght 300-700.
mmb-serif.woff2 = Noto Serif KR (c) Google, SIL OFL 1.1. Subset of serif glyphs used on this page, renamed 'MMB Serif', wght 400-700.
Rebuild with build_fonts.py after changing page text; missing glyphs fall back to system fonts.
Serif text: h1, h2, logo, 美无比 big type, 4.82, course hanja in tables, footer name (새판 261212).
Serif glyph list: serif_chars.txt (edit it when serif text changes). Rebuild: python fonts/build_fonts.py index.html <PretendardVariable.ttf> <NotoSerifKR[wght].ttf> fonts
