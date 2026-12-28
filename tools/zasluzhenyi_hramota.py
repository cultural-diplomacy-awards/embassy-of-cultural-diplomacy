"""Чистий бланк грамоти «Заслужений митець України» з PDF-макета: без імені, країни, опису, номера й дати.
python3 tools/zasluzhenyi_hramota.py <макет.pdf> <бланк.pdf>  (векторний макет не чіпається; у репозиторій іде лише картинка)"""
import sys,pikepdf,io
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
d=pikepdf.open(sys.argv[1]);pg=d.pages[0];out=[];bt=0
for ops,op in pikepdf.parse_content_stream(pg):
    o=str(op)
    if o=='BT': bt+=1
    if o in('Tj','TJ') and bt==4: tail_n=globals().get('tail_n',0)+1
    if o in('Tj','TJ') and bt==4 and tail_n>3: continue              # ім'я, країна, опис
    if o in('Tj','TJ') and bt==5: 
        sig=globals().get('sig',0)+1
        if sig>1: continue                                            # рядки під підписом — нижче, без одруківок
    out.append((ops,op))
pg.Contents=d.make_stream(pikepdf.unparse_content_stream(out))
pdfmetrics.registerFont(TTFont('L','/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'))
b=io.BytesIO();c=canvas.Canvas(b,pagesize=(595.276,841.89));c.setFont('L',12);c.setFillGray(.16)
for i,t in enumerate(['Голова Громадської організації','«Посольство культурної дипломатії»','Рішення про реєстрацію ГО № 923 від 13.03.2025 року','Рішення про присвоєння почесного звання','№ _______ від ________________ року, м. Київ.']):
    c.drawString(105.8,141.4-i*13.5,t)
c.save();b.seek(0);o=pikepdf.open(b);pg.add_overlay(o.pages[0]);d.save(sys.argv[2])
