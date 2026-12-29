from hall import *
s=S();lantern(s,(rot(0,np.pi/6,0),(0,0,0)))
s2=S.__new__(S);W,H=700,1180
eye=(0,1.15,7.2);look=(0,1.02,0);fov=2*np.degrees(np.arctan(1.10/7.2))
# тепле світло чаш обабіч, полум'я свічки всередині, темна зала для відблисків
s.box((0,-3,0),(9,.02,9),STONE) if 0 else None
L=[[0,.98,0,.09,2.6,1.4,.6,0],[-3.2,1.2,2.6,.3,17,9.2,3.6,0],[3.2,1.2,2.6,.3,17,9.2,3.6,0],[0,4.5,3.5,.6,11,7,3.8,0],[0,-.6,2.5,.6,2.2,1.3,.7,0]]
a,b,g=render(s,W,H,81,eye,look,fov,L,(.09,.055,.03),4)
c=den(a,g,2,.22);al=np.clip(a[...,3],0,1);u=tone(c/np.maximum(al,.3)[...,None],1.35)
Image.fromarray(np.dstack([u,(al*255).astype('u1')]),'RGBA').save('likcut.png')
print([proj(p,eye,look,fov,W,H) for p in((0,0,0),(0,.80,0),(0,2.03,0),(.38,0,0))])
