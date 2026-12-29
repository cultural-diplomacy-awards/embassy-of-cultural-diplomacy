#!/usr/bin/env python3
"""Посвідчення Всесвітнього Ордена Зірки «Велич Жінки України» (з 29.12.2026).
Підпис і печатка в репозиторії НЕ лежать: беруться з бланка навички vkladysh-zolota-zirka (assets/blank.pdf).
  python3 tools/velich_posvidchennia.py --blank <…/vkladysh-zolota-zirka/assets/blank.pdf> \\
    --name "Анна Дмитрівна|Гецко" --country "Україна" --text "Рядок 1|Рядок 2|Рядок 3" \\
    --number 087 --date 22.12.2026 --out <тека поза репозиторієм>
Дає: PDF з печаткою, PDF без печатки, order-certificate.jpg (1636×1168) для сайту.
Знак «|» — новий рядок. Текст — до 5 рядків, щоб не зайти на підпис."""
import argparse, glob, os, re, subprocess, tempfile
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from PIL import Image
a = argparse.ArgumentParser()
for k in ('blank', 'name', 'text', 'number', 'date', 'out'): a.add_argument('--' + k, required=True)
a.add_argument('--country', default='Україна'); a = a.parse_args()
if not re.fullmatch(r'\d\d\.\d\d\.\d{4}', a.date): raise SystemExit('дата: ДД.ММ.РРРР')
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
if os.path.commonpath([os.path.realpath(a.out), os.path.realpath(R)]) == os.path.realpath(R): raise SystemExit('--out має бути поза репозиторієм')
os.makedirs(a.out, exist_ok=True)
D = '/usr/share/fonts/truetype/liberation/LiberationSerif-'
for n in ('Regular', 'Bold', 'BoldItalic'): pdfmetrics.registerFont(TTFont(n, D + n + '.ttf'))
T = tempfile.mkdtemp(); subprocess.run(['pdfimages', '-png', a.blank, T + '/i'], check=True, stderr=subprocess.DEVNULL)
P = lambda n: f'{T}/i-{n:03d}.png'
def rgba(c, m, o):
    i = Image.open(P(c)).convert('RGB'); i.putalpha(Image.open(P(m)).convert('L').resize(i.size)); i.save(f'{T}/{o}'); return f'{T}/{o}'
SIG, ST = rgba(4, 5, 'sig.png'), rgba(6, 7, 'st.png')
Image.open(R + '/velich-zhinky-ukrainy/orden-knyha/img/order-star.webp').convert('RGBA').save(T + '/star.png')
k = 72 / 130; sw = pdfmetrics.stringWidth
def make(out, stamp):  # координати — px бланка при 130 dpi
    c = canvas.Canvas(out, pagesize=(595, 842)); c.setTitle('Посвідчення Ордена «Велич Жінки України» № ' + a.number)
    def img(p, x0, y0, x1, y1): c.drawImage(p, x0*k, 842-y1*k, (x1-x0)*k, (y1-y0)*k, mask='auto')
    def t(s, cx, y, f, z, col=(0, 0, 0), x=None, mw=300):
        while sw(s, f, z) > mw*k: z -= .1
        c.setFillColorRGB(*col); c.setFont(f, z); c.drawString(x*k if x is not None else cx*k - sw(s, f, z)/2, 842-y*k, s)
    img(P(0), 187, 186, 543, 693); img(P(3), 543, 186, 897, 693)
    L, Q = 365, 720; NAVY = (.12, .24, .45); RED = (.82, .12, .12)
    img(R + '/logo.png', 196, 192, 262, 252)
    t('ГРОМАДСЬКА ОРГАНІЗАЦІЯ', 383, 243, 'Bold', 7.4); t('ПОСОЛЬСТВО КУЛЬТУРНОЇ ДИПЛОМАТІЇ', 383, 260, 'Bold', 7.4)
    w = 262; h = w*772/851; img(T + '/star.png', L-w/2, 425-h/2, L+w/2, 425+h/2)
    t('ВСЕСВІТНІЙ ОРДЕН', L, 586, 'Bold', 9.6, NAVY); t('«ВЕЛИЧ ЖІНКИ УКРАЇНИ»', L, 604, 'Bold', 9.6, NAVY)
    t(a.date, L, 631, 'Bold', 11); t('№ ' + a.number, L, 652, 'Bold', 11)
    t('НАГОРОДЖУЄТЬСЯ', Q, 254, 'Bold', 13, NAVY)
    for i, s in enumerate(a.name.split('|')): t(s, Q, 306+i*27, 'BoldItalic', 14.5, RED)
    t(a.country, Q, 364, 'BoldItalic', 9.5)
    ls = a.text.split('|')
    if len(ls) > 5: raise SystemExit('текст: не більше 5 рядків')
    for i, s in enumerate(ls): t(s, Q, 386+i*18, 'BoldItalic', 9)
    for i, s in enumerate(['Роман Володимирович Каширін', 'Голова Громадської організації', '«Посольство культурної дипломатії»', 'Рішення про реєстрацію № 923 від 13.03.2025']):
        t(s, 0, 608+i*13, 'Regular', 6.6, RED if i == 0 else (0, 0, 0), x=575)
    if stamp: img(SIG, 573, 490, 706, 556); img(ST, 696, 468, 888, 662)
    c.save()
b = f'{a.out}/Posvidchennia_Orden_{a.number}'
make(b + '_z_pechatkoiu.pdf', 1); make(b + '_bez_pechatky.pdf', 0)
subprocess.run(['cp', b + '_z_pechatkoiu.pdf', T + '/z.pdf']); subprocess.run(['pdftoppm', '-r', '300', '-png', T + '/z.pdf', T + '/p'], check=True)
s = 300/130; Image.open(glob.glob(T + '/p*.png')[0]).convert('RGB').crop([round(v*s) for v in (187.5, 186.5, 896.5, 692.5)]).save(a.out + '/order-certificate.jpg', quality=93, subsampling=0)
print('ok', a.out)
