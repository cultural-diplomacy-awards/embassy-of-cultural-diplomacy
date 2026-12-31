"""Підключає литі заголовки (assets/lyti, data-auto) до сторінок сайтів. Книги, журнали, гра й 3D-сходи — ні.
python3 tools/lyti_vstavka.py [версія]"""
import subprocess, re, sys, os
V = sys.argv[1] if len(sys.argv) > 1 else "202612301640"
SKIP = re.compile(r"knyha|^tools/|^akademiia-arkadiia/|/skhody/|zrazok|premiia/video|^(rytm|hippokrat|kulturna-dyplomatiia|zlatotvir|zhurnal-grandy-odesy)/|akademiia/zhurnal|velich-zhinky-ukrainy/almanakh")
NOH1 = ("embassy/index.html", "velich-zhinky-ukrainy/index.html", "zhurnal/index.html", "zhurnal-hippokrat/index.html")
n = 0
for f in subprocess.run(["git", "ls-files", "*.html"], capture_output=True, text=True).stdout.split():
    s = o = open(f, encoding="utf-8").read()
    s = re.sub(r"(lyti/(?:lyti|karta)\.js)(\?v=\d+)?", r"\1?v=" + V, s)
    if not SKIP.search(f) and "<h1" in s and "</body>" in s and "http-equiv=\"refresh\"" not in s:
        if f in NOH1: s = re.sub(r"<h1(?![^>]*data-nolyti)", "<h1 data-nolyti", s)
        if "lyti/lyti.js" in s: s = re.sub(r'<script(?![^>]*data-auto)([^>]*lyti/lyti\.js)', r"<script data-auto\1", s)
        else:
            r = "../" * f.count("/") + "assets/lyti/"
            i = s.rindex("</body>"); s = s[:i] + f'<script src="{r}karta.js?v={V}"></script><script data-auto src="{r}lyti.js?v={V}"></script>\n' + s[i:]
    # книги й журнали: assets/lyti/knyha.css після їхнього стилю
    m = re.search(r'<link[^>]*href="[^"]*(?:book|rytm|hippokrat|zlatotvir|zhurnal)\.css[^"]*"[^>]*>', s) if re.search(r"knyha|^(rytm|hippokrat|kulturna-dyplomatiia|zlatotvir)/|akademiia/zhurnal", f) and not f.startswith("tools/") else None
    s = re.sub(r"(lyti/knyha\.css\?v=)\d+", r"\g<1>" + V, s)
    if f == "order-nine-muses/knyha/index.html": m = re.search(r"</style>(?=\s*</head>)|</style>", s)
    if m and "lyti/knyha.css" not in s:
        s = s[:m.end()] + f'<link rel="stylesheet" href="{"../" * f.count("/")}assets/lyti/knyha.css?v={V}">' + s[m.end():]
    if s != o: open(f, "w", encoding="utf-8").write(s); n += 1
print(n)
