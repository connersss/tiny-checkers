import json,os,random,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh";MATE=100000;NODES=18000
ST=[[-1]*4 for _ in range(32)];JU=[[-1]*4 for _ in range(32)]
MP=[0]*32;KP=[0]*32;D={1:(0,1),-1:(2,3),2:(0,1,2,3),-2:(0,1,2,3)}
for q in range(32):
 r=q//4;f=(q%4)*2+r%2;v=[0,0,2,4,7,11,16,0][r]+3*(2<=r<=5 and 2<=f<=5)-(f in(0,7))+(r==0)*(8 if f in(2,6) else 4 if f==4 else 0)
 MP[q]=v;KP[q]=3*(min(f,7-f)+min(r,7-r))-6
 for d,(dr,df) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r1,f1=r+dr,f+df
  if 0<=r1<8 and 0<=f1<8:
   ST[q][d]=r1*4+f1//2;r2,f2=r1+dr,f1+df
   if 0<=r2<8 and 0<=f2<8: JU[q][d]=r2*4+f2//2
R=random.Random(9)
Z=[[R.getrandbits(64) for _ in range(32)] for _ in range(5)]
C=[[0]*32 for _ in range(5)]
for q in range(32): C[3][q]=100+MP[q];C[4][q]=175+KP[q];C[1][q]=-100-MP[31-q];C[0][q]=-175-KP[31-q]
TT={};N=[0];LIM=[0];E=[0];NN=[0];KL=[0]*512;Ab=Exception
def A(x,p): return x-p if x>MATE-500 else x+p if x<-MATE+500 else x
def jm(b,q,p,path,caps,out,s):
 mv=False
 for d in D[p]:
  m=ST[q][d];l=JU[q][d]
  if m<0 or l<0 or b[l] or b[m]*s>=0: continue
  v=b[m];b[q]=0;b[m]=0;b[l]=p
  cr=(s==1 and l>=28) or (s==-1 and l<4)
  if cr: b[l]=2*s;out.append((path+(l,),caps+((m,v),)))
  else: jm(b,l,p,path+(l,),caps+((m,v),),out,s)
  b[q]=p;b[m]=v;b[l]=0;mv=True
 if not mv and caps: out.append((path,caps))
def gen(b,s):
 out=[]
 for q,p in enumerate(b):
  if p*s>0: jm(b,q,p,(q,),(),out,s)
 if out: return out
 for q,p in enumerate(b):
  if p*s<=0: continue
  for d in D[p]:
   t=ST[q][d]
   if t>=0 and not b[t]: out.append(((q,t),()))
 return out
def mk(b,mv,s,h):
 f,t=mv[0][0],mv[0][-1];p=b[f];b[f]=0;h^=Z[p+2][f];E[0]-=C[p+2][f]
 for c,v in mv[1]: b[c]=0;h^=Z[v+2][c];E[0]-=C[v+2][c];NN[0]-=1
 n=2*s if p==s and ((s==1 and t>=28) or (s==-1 and t<4)) else p
 b[t]=n;h^=Z[n+2][t];E[0]+=C[n+2][t]
 return h,p
def un(b,mv,s,h,p):
 f,t=mv[0][0],mv[0][-1];n=b[t];b[t]=0;h^=Z[n+2][t];E[0]-=C[n+2][t]
 for c,v in mv[1]: b[c]=v;h^=Z[v+2][c];E[0]+=C[v+2][c];NN[0]+=1
 b[f]=p;h^=Z[p+2][f];E[0]+=C[p+2][f]
 return h
def sr(b,s,d,a,B,ply,q,h):
 N[0]+=1
 if N[0]>LIM[0]: raise Ab
 if q>=40: return 0
 ms=gen(b,s)
 if not ms: return -MATE+ply
 if d<=0 and not ms[0][1]: return (E[0]+int(E[0]*(24-NN[0])/96))*s
 key=(h,s,q);e=TT.get(key)
 if e and e[0]>=d:
  sc=A(e[1],ply)
  if e[3]==0 or (e[3]==1 and sc>=B) or (e[3]==2 and sc<=a): return sc
 tm=e[2] if e else None;k1=KL[ply*2];k2=KL[ply*2+1]
 ms.sort(key=lambda mv: 99999 if mv==tm else 1000+sum(175 if abs(v)==2 else 100 for _,v in mv[1]) if mv[1] else 500 if (mv[0][0]|mv[0][-1]<<5) in(k1,k2) else 0,reverse=True)
 best=-MATE-1;bm=ms[0];a0=a
 for mv in ms:
  h2,p=mk(b,mv,s,h)
  sc=-sr(b,-s,d-1 if d>0 else 0,-B,-a,ply+1,0 if mv[1] else q+1,h2)
  h=un(b,mv,s,h2,p)
  if sc>best: best=sc;bm=mv
  if sc>a: a=sc
  if a>=B:
   if not mv[1]: KL[ply*2+1]=k1;KL[ply*2]=mv[0][0]|mv[0][-1]<<5
   break
 fl=2 if best<=a0 else 1 if best>=B else 0
 TT[key]=(d,A(best,-ply),bm,fl)
 return best
def choose(b,s,q,h):
 ms=gen(b,s)
 if len(ms)==1: return ms[0]
 N[0]=0;LIM[0]=NODES;best=ms[0];order=ms[:]
 for d in range(1,15):
  scs=[]
  try:
   a=-MATE-1
   for mv in order:
    h2,p=mk(b,mv,s,h)
    sc=-sr(b,-s,d-1,-MATE-1,-a,1,0 if mv[1] else q+1,h2)
    h=un(b,mv,s,h2,p)
    scs.append((sc,mv))
    if sc>a: a=sc
    if sc>=MATE-50: break
  except Ab: break
  if not scs: break
  scs.sort(key=lambda t:-t[0]);best=scs[0][1];order=[m for _,m in scs]
  if scs[0][0]>=MATE-50: break
 return best
def post(p,body):
 with u.urlopen(U+p,json.dumps(body).encode()) as r: return json.load(r)
def parse(p):
 f=p.split();return [{"b":1,"B":2,"w":-1,"W":-2}.get(c,0) for c in f[0]],int(f[2])
while True:
 g=post("/game",{})
 if g["status"]=="done": break
 while g["status"]=="your_move":
  b,q=parse(g["position"]);s=1 if g["colour"]=="black" else -1;h=0;E[0]=0;NN[0]=0
  for i,p in enumerate(b):
   if p: h^=Z[p+2][i];E[0]+=C[p+2][i];NN[0]+=1
  mv=choose(b,s,q,h);ms="".join(F[(q%4)*2+(q//4)%2]+str(q//4+1) for q in mv[0])
  if ms not in g["legal_moves"]: ms=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":ms})
