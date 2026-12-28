"""Обкладинка посвідчення «Заслужений митець України», чітко (за світлиною), і обробка світлини набору.
python3 tools/3d/zasluzhenyi_cover.py [світлина набору]"""
import sys,os,cv2,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import zasluzhenyi_svg as Z
from playwright.sync_api import sync_playwright
W,H=1200,1716;k=W*.229/Z.R;ex,ey=W*.5,H*.375
emb=Z.inside(Z.col(Z.ear_fill()+Z.bars())+Z.wires(12)+Z.text(),742)+f'<circle cx="{Z.CX}" cy="{Z.CY}" r="750" fill="none" stroke="#fff" stroke-width="56"/>'
F='font-family="DejaVu Serif Condensed" font-stretch="condensed" font-weight="700" fill="#fff" text-anchor="middle" lengthAdjust="spacingAndGlyphs"'
t=lambda y,s,w,x:f'<text x="{W/2}" y="{y}" font-size="{s}" textLength="{w}" {F}>{x}</text>'
foil=f'<g transform="translate({ex-Z.CX*k} {ey-Z.CY*k}) scale({k})">{emb}</g>'+t(1130,112,620,'ПОСВІДЧЕННЯ')+t(1215,68,655,'ДО ПОЧЕСНОГО ЗВАННЯ')+t(1297,68,300,'ТА МЕДАЛІ')+t(1383,72,890,'ЗАСЛУЖЕНИЙ МИТЕЦЬ УКРАЇНИ')
svg=f'''<body style="margin:0;background:transparent"><svg width="{W}" height="{H}" style="display:block"><defs>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff3c4"/><stop offset=".22" stop-color="#e9c670"/><stop offset=".42" stop-color="#fbe9ae"/><stop offset=".62" stop-color="#d9a94e"/><stop offset=".8" stop-color="#f8e09a"/><stop offset="1" stop-color="#d6a548"/></linearGradient>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1f3a6b"/><stop offset=".45" stop-color="#132750"/><stop offset="1" stop-color="#0a1838"/></linearGradient>
<filter id="l" x="0" y="0" width="1" height="1"><feTurbulence type="fractalNoise" baseFrequency=".16 .2" numOctaves="3" seed="8"/><feDiffuseLighting surfaceScale="1.5" lighting-color="#fff"><feDistantLight azimuth="235" elevation="58"/></feDiffuseLighting></filter>
<filter id="e" x="-5%" y="-5%" width="110%" height="110%"><feDropShadow dx="-1.6" dy="-1.6" stdDeviation="1" flood-color="#040a1c" flood-opacity=".85"/><feDropShadow dx="1.2" dy="1.4" stdDeviation=".7" flood-color="#6f8fc8" flood-opacity=".3"/></filter>
<mask id="m">{foil}</mask><clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="url(#b)"/><rect width="{W}" height="{H}" filter="url(#l)" style="mix-blend-mode:soft-light" opacity=".3"/>
<rect x="5" y="5" width="{W-10}" height="{H-10}" rx="20" fill="none" stroke="#7d9bd0" stroke-opacity=".35" stroke-width="4"/><rect x="0" width="26" height="{H}" fill="#050d24" opacity=".3"/>
<g filter="url(#e)"><rect width="{W}" height="{H}" fill="url(#g)" mask="url(#m)"/></g></g></svg>'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':W,'height':H});g.set_content(svg);g.wait_for_timeout(500);g.screenshot(path='/tmp/cover.png',omit_background=True);b.close()
c=cv2.imread('/tmp/cover.png',-1);cv2.imwrite('zasluzhenyi/posvidchennia.webp',c,[1*cv2.IMWRITE_WEBP_QUALITY,90])
cv2.imwrite('planka/i/posvidchennia-mytets.webp',cv2.resize(c,(360,515),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,92])
d=cv2.imread('zasluzhenyi/medal-disk.webp',-1);cv2.imwrite('planka/i/medal-mytets.webp',cv2.resize(d,(420,420),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,92])
if len(sys.argv)>1:
    i=cv2.imread(sys.argv[1]);i=cv2.fastNlMeansDenoisingColored(i,None,2,4,5,15)
    i=cv2.resize(i,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4)
    L=cv2.cvtColor(i,cv2.COLOR_BGR2LAB).astype(np.float32);l=L[:,:,0]
    lo,hi=np.percentile(l,.3),np.percentile(l,99.3);l=np.clip((l-lo)/(hi-lo),0,1)**.88
    l=l+.75*(l-cv2.GaussianBlur(l,(0,0),2.2))+.18*(l-cv2.GaussianBlur(l,(0,0),28));L[:,:,0]=np.clip(l,0,1)*250
    paper=(L[:,:,0]>205);  # папір — нейтрально білий
    for q in(1,2): L[:,:,q]=128+(L[:,:,q]-128-(np.median(L[:,:,q][paper])-128)*.8)*1.12
    i=cv2.cvtColor(np.clip(L,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
    cv2.imwrite('zasluzhenyi/nabir.jpg',i[110:],[cv2.IMWRITE_JPEG_QUALITY,88])
