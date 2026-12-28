import math
# вишиваний орнамент рамки: ромби з хрестиками
u=26
def border(W,H,m):
    s=''
    nx=round((W-2*m)/ (2*u)); sx=(W-2*m)/nx; ny=round((H-2*m)/(2*u)); sy=(H-2*m)/ny
    def d(x,y):
        r=11
        return f'<path d="M{x:.1f} {y-r:.1f}l{r} {r}l{-r} {r}l{-r} {-r}z"/><path d="M{x:.1f} {y-4:.1f}l4 4l-4 4l-4 -4z" fill="url(#g)"/>'
    pts=[(m+i*sx,yy) for i in range(1,nx) for yy in (m,H-m)]+[(xx,m+j*sy) for j in range(1,ny) for xx in (m,W-m)]
    for x,y in pts: s+=d(x,y)
    for i in range(nx):
        for yy in (m,H-m):
            x=m+(i+.5)*sx; s+=f'<circle cx="{x:.1f}" cy="{yy}" r="2.6" fill="url(#g)" stroke="none"/>'
    for j in range(ny):
        for xx in (m,W-m):
            y=m+(j+.5)*sy; s+=f'<circle cx="{xx}" cy="{y:.1f}" r="2.6" fill="url(#g)" stroke="none"/>'
    for x in (m,W-m):
        for y in (m,H-m): s+=f'<path d="M{x} {y-21}l21 21l-21 21l-21 -21z" fill="#0a1a55"/><path d="M{x} {y-12}l12 12l-12 12l-12 -12z" fill="url(#g)"/>'
    return s
W,H=1248,2071
cx,cy=624,985
rays=''.join(f'<path transform="rotate({i*5} {cx} {cy})" d="M{cx-(2.2 if i%2 else 4)} {cy-90}L{cx} {cy-(490 if i%2 else 540)}L{cx+(2.2 if i%2 else 4)} {cy-90}z" opacity="{.35 if i%2 else .6}"/>' for i in range(72))
R=505; sq=R*1.0
ticks=''.join(f'<path transform="rotate({i*3} {cx} {cy})" d="M{cx} {cy-R}v{16 if i%5==0 else 8}"/>' for i in range(120))
geo=f'''<g fill="none" stroke="url(#g)" stroke-width="2.4" opacity=".62"><circle cx="{cx}" cy="{cy}" r="{R}"/><circle cx="{cx}" cy="{cy}" r="{R-24}" stroke-width="1.2"/>{ticks}
<rect x="{cx-410}" y="{cy-325}" width="820" height="820" stroke-width="1.8"/>
<g stroke-width="1" opacity=".75"><path d="M{cx} {cy-R}L{cx-R*.866:.0f} {cy+R/2:.0f}H{cx+R*.866:.0f}ZM{cx} {cy+R}L{cx-R*.866:.0f} {cy-R/2:.0f}H{cx+R*.866:.0f}Z"/></g></g>'''
html=f'''<!DOCTYPE html><html lang="uk"><meta charset="utf-8"><style>
*{{margin:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;position:relative;overflow:hidden;background:url(leo.jpg) 0 0/100% 100%;font-family:Lora,serif;color:#f6dfa2;text-align:center}}
svg.l,.a{{position:absolute;left:0;top:0;width:{W}px}}svg.l{{height:{H}px}}
.t{{position:absolute;left:112px;width:1024px;top:116px}}
.dv{{top:300px;font:italic 500 40px Lora;letter-spacing:.02em;color:#ffeec2}}
.m{{position:absolute;left:104px;top:1262px;width:178px;filter:drop-shadow(0 12px 16px rgba(0,2,20,.85))}}
.sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(2,6,32,.55),transparent 20%,transparent 66%,rgba(3,8,40,.74) 78%,rgba(3,8,40,.97) 84%)}}
.r{{top:1626px;font:600 25px Montserrat;letter-spacing:.17em;color:#f3d58c;word-spacing:.1em}}
.h{{top:1676px;font:700 66px/1.12 Lora;color:#fff6dd;text-shadow:0 3px 14px #020824}}
.s{{top:1838px;font:500 32px/1.4 Lora;color:#f2dcA6}}
.f{{top:1932px;padding:0 104px;display:flex;justify-content:space-between;font:600 24px Montserrat;color:#f3d58c;letter-spacing:.03em}}
i.b{{font-style:normal;margin:0 .35em;color:#d9a13a}}
</style><body>
<svg class="l" viewBox="0 0 {W} {H}"><defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="{H}"><stop offset="0" stop-color="#fff0b8"/><stop offset=".2" stop-color="#d79b34"/><stop offset=".42" stop-color="#ffe39a"/><stop offset=".6" stop-color="#b9791f"/><stop offset=".8" stop-color="#ffdf92"/><stop offset="1" stop-color="#c98a2a"/></linearGradient><radialGradient id="q"><stop offset="0" stop-color="#ffdc86" stop-opacity=".95"/><stop offset=".5" stop-color="#c47a14" stop-opacity=".42"/><stop offset="1" stop-color="#e2a23c" stop-opacity="0"/></radialGradient></defs>
</svg><div class="sh"></div>
<svg class="l" viewBox="0 0 {W} {H}"><path fill="#050e3a" fill-opacity=".86" fill-rule="evenodd" d="M0 0H{W}V{H}H0ZM72 72V{H-72}H{W-72}V72Z"/><g fill="none" stroke="url(#g)"><rect x="24" y="24" width="{W-48}" height="{H-48}" stroke-width="5"/><rect x="72" y="72" width="{W-144}" height="{H-144}" stroke-width="2.5"/></g><g fill="none" stroke="url(#g)" stroke-width="2.6">{border(W,H,48)}</g><path d="M330 1908H918" stroke="url(#g)" stroke-width="2"/></svg>
<img class="t" src="uk.png"><div class="a dv">Мистецтво, що сяє крізь віки</div>
<div class="a r">ЖИВОПИС<i class="b">◆</i>МУЗИКА<i class="b">◆</i>ТЕАТР<i class="b">◆</i>СЛОВО<i class="b">◆</i>СКУЛЬПТУРА</div>
<div class="a h">Творці, чиї імена<br>засяяли золотом</div>
<div class="a s">Почесна відзнака «Заслужений митець України»</div>
<div class="a f"><span>ГО «Посольство культурної дипломатії»</span><span>Зима–весна 2027</span></div>
</body></html>'''
open('cover.html','w').write(html)
