import sys,math,io,subprocess,numpy as np,cv2
sys.path.insert(0,'/home/claude/embassy-of-cultural-diplomacy/tools')
import lyti_litery as L
from PIL import Image
S={}
def rot(p,n,cx,cy,o=0): return ''.join(f'<g transform="rotate({o+i*360/n} {cx} {cy})">{p}</g>' for i in range(n))
W='fill="#fff"'  # white = cut out
# квітка-соняшник із листям
pet='<path d="M500 200C448 130 456 50 500 0C544 50 552 130 500 200Z"/>'
pet2='<path d="M500 214C472 150 478 96 500 62C522 96 528 150 500 214Z"/>'
S['flower']='<g transform="translate(0 40)">'+rot(pet.replace('200C','192C'),14,500,350,0)+'<circle cx="500" cy="350" r="138" fill="#fff"/><circle cx="500" cy="350" r="122"/>'+''.join(f'<circle cx="{500+9.2*math.sqrt(k)*1.0*math.cos(k*2.39996)*1.35:.1f}" cy="{350+9.2*math.sqrt(k)*1.35*math.sin(k*2.39996):.1f}" r="6.2" fill="#fff"/>' for k in range(1,70))+'</g><path d="M478 690C482 820 470 900 452 984H500C512 900 518 820 522 690Z"/><path d="M476 900C400 790 290 770 170 800C240 900 360 950 472 930Z"/><path d="M512 860C580 750 700 730 826 756C760 862 640 912 508 896Z"/><path d="M220 812C310 820 400 860 470 918" stroke="#fff" stroke-width="9" fill="none"/><path d="M776 770C690 780 590 820 516 880" stroke="#fff" stroke-width="9" fill="none"/>'
# дзвін
S['bell']='<path d="M500 60a56 56 0 1 0 .1 0ZM500 92a26 26 0 1 1-.1 0Z" fill-rule="evenodd"/><path d="M450 176H550C700 214 716 380 730 540C738 640 780 690 836 742V776H164V742C220 690 262 640 270 540C284 380 300 214 450 176Z"/><rect x="150" y="794" width="700" height="44" rx="22"/><path d="M420 856H580A80 80 0 0 1 420 856Z"/><path d="M286 610C420 636 580 636 714 610" stroke="#fff" stroke-width="10" fill="none"/><path d="M300 470C420 494 580 494 700 470" stroke="#fff" stroke-width="10" fill="none"/>'+''.join(f'<path d="M{330+i*68} {540+(6 if 0<i<5 else 0)}l22 26l-22 26l-22 -26z" fill="#fff"/>' for i in range(6))+'<path d="M86 330V160L206 130V300a40 32 0 1 1-22 -29V186L108 205V330a40 32 0 1 1-22 -29Z"/><path d="M900 250V110H922C926 150 970 160 962 214C950 190 934 182 922 180V250a40 32 0 1 1-22 -29Z"/>'
# маски
def mask(sm):
    m='M-150 60C-90 170 90 170 150 60C80 104 -80 104 -150 60Z' if sm else 'M-130 150C-90 60 90 60 130 150C70 104 -70 104 -130 150Z'
    e='M-160 -70C-130 -120 -70 -120 -46 -66C-80 -86 -124 -86 -160 -70Z' if sm else 'M-160 -96C-120 -110 -70 -84 -46 -40C-90 -50 -134 -62 -160 -96Z'
    return f'<path d="M-250 -220C-120 -262 120 -262 250 -220C268 0 210 210 0 300C-210 210 -268 0 -250 -220Z"/><path d="{m}" fill="#fff"/><path d="{e}" fill="#fff"/><path d="{e}" fill="#fff" transform="scale(-1 1)"/><path d="M-18 -50C-14 10 -40 30 0 36C40 30 14 10 18 -50" fill="none" stroke="#fff" stroke-width="8"/><path d="M-176 {-150 if sm else -140}C-130 {-190 if sm else -170} -80 {-180 if sm else -140} -44 {-140 if sm else -110}M176 {-150 if sm else -140}C130 {-190 if sm else -170} 80 {-180 if sm else -140} 44 {-140 if sm else -110}" fill="none" stroke="#fff" stroke-width="11"/>'
rb='<path d="M96 250C10 330 80 420 30 520C10 600 70 640 60 720L120 690C130 610 76 580 100 510C140 410 80 350 130 286Z"/>'
S['masks']=rb+f'<g transform="translate(1000 60) scale(-1 1)">{rb}</g><g transform="translate(650 580) rotate(12)">{mask(0)}</g><g transform="translate(360 400) rotate(-12)"><path d="M-268 -240C-120 -284 120 -284 268 -240C288 0 224 226 0 322C-224 226 -288 0 -268 -240Z" fill="#fff"/>{mask(1)}</g>'
# книга й перо
S['quill']='<path d="M500 640C400 560 220 550 70 600V900C220 850 400 860 500 940C600 860 780 850 930 900V600C780 550 600 560 500 640Z"/><path d="M500 640V940" stroke="#fff" stroke-width="12"/>'+''.join(f'<path d="M128 {y}C240 {y-28} 360 {y-14} 450 {y+44}M872 {y}C760 {y-28} 640 {y-14} 550 {y+44}" fill="none" stroke="#fff" stroke-width="10"/>' for y in (664,720,776))+'<path d="M474 690L500 520C420 400 480 200 800 30C830 240 770 460 548 540L506 700Z" stroke="#fff" stroke-width="16"/><path d="M516 590C560 400 660 220 780 70" fill="none" stroke="#fff" stroke-width="11"/><path d="M566 420L500 400M604 340L536 300M656 256L600 216M590 380L690 390M640 300L748 290" stroke="#fff" stroke-width="9"/>'
# постать із порожнечею
S['figure']='<path d="M520 20C600 20 640 80 626 150C616 206 580 226 566 250C660 270 720 340 716 440C712 520 650 560 640 640C632 720 680 770 672 880H330C318 770 372 700 372 620C372 540 296 500 300 400C304 310 370 262 460 248C448 224 420 200 420 140C420 70 460 20 520 20Z"/><path d="M526 70C566 74 588 110 576 150C566 184 530 200 500 190C480 150 490 90 526 70Z" fill="#fff"/><path d="M470 320C560 300 640 350 630 430C620 500 540 520 520 610C508 660 540 720 520 800C450 780 430 700 450 620C466 540 400 500 392 430C388 370 420 332 470 320Z" fill="#fff"/><rect x="270" y="900" width="460" height="46" rx="8"/><rect x="220" y="956" width="560" height="38" rx="8"/>'
# золота спіраль — пропорція
def spiral():
    p=[];q=[]
    for k in range(0,301):
        t=k/300*4.6*math.pi; r=7*math.exp(.2135*t); w=.10*r+3
        for a,ls in ((r+w,p),(r-w,q)): ls.append((500+a*math.cos(t-.6),520+a*math.sin(t-.6)))
    k=430/max(math.hypot(x-500,y-520) for x,y in p)
    f=lambda x,y:f'{500+(x-500)*k:.1f} {500+(y-520)*k:.1f}'
    return 'M'+'L'.join(f(*a) for a in p)+'L'+'L'.join(f(*a) for a in q[::-1])+'Z'
S['spiral']=f'<path d="{spiral()}"/><circle cx="500" cy="500" r="17"/>'+rot('<path d="M500 0l15 34l-15 34l-15 -34z"/>',24,500,500)
# бронзовий птах, що злітає з п’єдесталу
S['bird']='<path d="M150 300C200 250 262 252 300 300C340 356 380 396 440 410C420 300 470 130 640 20C632 80 650 100 700 90C680 140 700 160 752 156C724 206 744 226 800 226C764 280 776 300 826 312C776 372 730 420 676 452C730 470 800 470 900 440C860 520 780 590 660 606C560 622 440 610 360 540C300 486 290 420 262 372C240 336 200 318 150 300Z"/><circle cx="246" cy="300" r="13" fill="#fff"/><path d="M640 130C560 210 520 320 530 430M694 206C630 270 590 350 588 440M752 284C700 330 660 390 648 452" fill="none" stroke="#fff" stroke-width="13"/><path d="M640 540C720 540 790 520 850 484" fill="none" stroke="#fff" stroke-width="11"/><path d="M476 596H530L516 790H490Z"/><path d="M350 800H656L640 850H366Z"/><path d="M380 866H626V924H380Z"/><path d="M310 940H696V994H310Z"/>'
SS=L.SS
lay={}
for n,b in S.items():
    N=1000*SS
    open(f'em/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-20 -20 1040 1040"><rect x="-20" y="-20" width="1040" height="1040" fill="#fff"/><g fill="#000" stroke="none">{b}</g></svg>')
    png=subprocess.run(['rsvg-convert','-w',str(N),f'em/{n}.svg'],capture_output=True,check=True).stdout
    m=255-np.asarray(Image.open(io.BytesIO(png)).convert('L'))
    a=np.pad(m,((20,130),(20,20))).astype(np.float32)/255
    lay[n]=Image.fromarray(L.cast(a,480*1.0)); lay[n].save(f'em/{n}.png')
# тло: оксамит із променями й колами
w,h=1248,2071; cx,cy=624,800
rays=''.join(f'<path transform="rotate({i*5} {cx} {cy})" d="M{cx-(3 if i%2 else 6)} {cy-90}L{cx} {cy-(560 if i%2 else 690)}L{cx+(3 if i%2 else 6)} {cy-90}z" opacity="{.28 if i%2 else .5}"/>' for i in range(72))
R=560
tk=''.join(f'<path transform="rotate({i*3} {cx} {cy})" d="M{cx} {cy-R}v{18 if i%5==0 else 9}"/>' for i in range(120))
sv=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><defs><radialGradient id="q" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="640"><stop offset="0" stop-color="#ffcf6b" stop-opacity=".55"/><stop offset=".5" stop-color="#c47a14" stop-opacity=".2"/><stop offset="1" stop-color="#c47a14" stop-opacity="0"/></radialGradient></defs><circle cx="{cx}" cy="{cy}" r="640" fill="url(#q)"/><g fill="#f0c870">{rays}</g><g fill="none" stroke="#f0c870" stroke-width="2.4" opacity=".6"><circle cx="{cx}" cy="{cy}" r="{R}"/><circle cx="{cx}" cy="{cy}" r="{R-28}" stroke-width="1.2"/>{tk}</g></svg>'
open('em/bg.svg','w').write(sv); subprocess.run(['rsvg-convert','-w',str(w),'em/bg.svg','-o','em/bg.png'],check=True)
bg=Image.open('velvet.jpg').resize((w,h),Image.LANCZOS).convert('RGBA'); bg.alpha_composite(Image.open('em/bg.png').convert('RGBA'))
for n,i in lay.items():
    j=i.resize((900,int(i.height*900/i.width)),Image.LANCZOS); c=bg.copy()
    sh=Image.new('RGBA',bg.size,(0,0,20,0)); sa=Image.new('L',bg.size,0); sa.paste(j.getchannel('A'),(174,cy-450+34)); sa=Image.fromarray((cv2.GaussianBlur(np.asarray(sa),(0,0),26)*.75).astype(np.uint8)); sh.putalpha(sa)
    c.alpha_composite(sh); c.alpha_composite(j,(174,cy-450+10)); c.convert('RGB').save(f'em/{n}.jpg',quality=88)
t=Image.new('RGB',(6*400,664))
for k,n in enumerate(lay): t.paste(Image.open(f'em/{n}.jpg').resize((400,664)),(k*400,0))
t.save('v.jpg')
