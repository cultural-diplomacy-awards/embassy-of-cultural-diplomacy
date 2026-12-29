import re,base64,zlib,numpy as np,json
D='/home/claude/embassy-of-cultural-diplomacy/akademiia-arkadiia/'
PAR=[-1,0,1,2,3,4,4,4,4,4,2,10,11,12,2,14,15,16,0,18,19,0,21,22,2]
B=dict(pel=0,spi=1,che=2,nec=3,hea=4,jaw=5,lidL=6,lidR=7,eyeL=8,eyeR=9,shL=10,uaL=11,laL=12,haL=13,shR=14,uaR=15,laR=16,haR=17,ulL=18,llL=19,ftL=20,ulR=21,llR=22,ftR=23,cap=24)
def load(k):
    s=open(D+f'p-{k}.js').read(); j=json.loads(re.search(r'j:(\[\[.*?\]\])',s).group(1)); e=json.loads(re.search(r'e:(\[[^\]]*\])',s).group(1))
    b=zlib.decompress(base64.b64decode(re.search(r'b:"([^"]+)"',s).group(1)))
    nv,ni,nh=np.frombuffer(b,'<i4',3); o=12
    def rd(t,n):
        nonlocal o; a=np.frombuffer(b,t,n,o); o+=a.nbytes; return a
    pos=rd('<i2',nv*3).reshape(-1,3)/8000.; nr=rd('i1',nv*3).reshape(-1,3)/127.; ao=rd('u1',nv); mt=rd('u1',nv); uv=rd('<u2',nv*2); bi=rd('u1',nv*4).reshape(-1,4); bw=rd('u1',nv*4).reshape(-1,4)/255.
    o+=(4-(o-12)%4)%4; ix=rd('<u4',ni).reshape(-1,3); G=[]
    for g in range(nh):
        n,K,w,kd=rd('<i4',4); a=rd('<i2',n*K*3).reshape(n,K,3)/8000.; o+=(4-(n*K*6)%4)%4; G.append((kd,w/1e6,a))
    return dict(j=np.array(j),e=e,pos=pos,nr=nr,ao=ao,mt=mt,bi=bi,bw=bw,ix=ix,hair=G)
def pal(p,R,root=(0,0,0)):
    X=np.zeros((25,3,4))
    for i in range(25):
        a,b,c=R.get(i,(0,0,0)); sa,ca,sb,cb,sc,cc=np.sin(a),np.cos(a),np.sin(b),np.cos(b),np.sin(c),np.cos(c)
        m=np.array([[cb*cc+sb*sa*sc,-cb*sc+sb*sa*cc,sb*ca],[ca*sc,ca*cc,-sa],[-sb*cc+cb*sa*sc,sb*sc+cb*sa*cc,cb*ca]]); j=p['j'][i]; t=j-m@j
        if i==0:t=t+np.array(root)
        if PAR[i]<0: X[i,:,:3]=m;X[i,:,3]=t
        else:
            A=X[PAR[i]]; X[i,:,:3]=A[:,:3]@m; X[i,:,3]=A[:,:3]@t+A[:,3]
    return X
def skin(p,X,v,bi,bw):
    M=(X[bi]*bw[:,:,None,None]).sum(1); return np.einsum('nij,nj->ni',M[:,:,:3],v)+M[:,:,3]
if __name__=='__main__':
    for k in('museA','museB','museC'):
        p=load(k);print(k,len(p['pos']),len(p['ix']),{int(m):int((p['mt']==m).sum()) for m in np.unique(p['mt'])},[(g[0],g[1],g[2].shape) for g in p['hair']],p['pos'].min(0),p['pos'].max(0))
        for m in np.unique(p['mt']): q=p['pos'][p['mt']==m]; print(m,q.min(0).round(2),q.max(0).round(2))
