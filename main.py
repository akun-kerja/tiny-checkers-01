import json,os,sys,urllib.request as R
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("e")
def P(p,b):
 q=R.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with R.urlopen(q) as r:return json.load(r)
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for s in range(32):
 r=s//4;f=(s%4)*2+r%2
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[s][d]=x*4+y//2
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[s][d]=x*4+y//2
M=[[0]*32 for _ in range(32)]
for s in range(32):
 for d in range(4):
  if J[s][d]>=0:M[s][J[s][d]]=S[s][d]
A=[0,0,2,4,7,11,16,0]
PS=[0]*32;PK=[0]*32
for s in range(32):
 r=s//4;f=(s%4)*2+r%2
 PS[s]=A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f==0 or f==7)+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0)
 PK[s]=3*(min(f,7-f)+min(r,7-r))-6
def _j(b,s,p,pa,out,w):
 a=0
 for d in range(4):
  m=S[s][d];t=J[s][d]
  if t>=0 and not b[t] and b[m] and (b[m]-1)//2!=w and (p%2==0 or (d<2)==(w==0)):
   a=1;v=b[m];b[m]=0;b[s]=0;b[t]=p
   if (w==0 and t>=28) or (w==1 and t<4):out.append(pa+(t,))
   else:_j(b,t,p,pa+(t,),out,w)
   b[m]=v;b[s]=p;b[t]=0
 if not a and len(pa)>1:out.append(pa)
def gn(b,w):
 c=[];m=[]
 for s,p in enumerate(b):
  if p and (p-1)//2==w:
   for d in range(4):
    if p%2 and (d<2)!=(w==0):continue
    t=S[s][d]
    if t<0:continue
    q=b[t]
    if not q:m.append((s,t))
    elif (q-1)//2!=w:
     u=J[s][d]
     if u>=0 and not b[u]:_j(b,s,p,(s,),c,w);break
 return (c,1) if c else (m,0)
def ap(b,m):
 c=b[:];p=c[m[0]];c[m[0]]=0
 for a,z in zip(m,m[1:]):
  q=M[a][z]
  if q:c[q]=0
 c[m[-1]]=p+((p==1 and m[-1]>27) or (p==3 and m[-1]<4))
 return c
def ev(b,w):
 s=0;n=0;mt=0
 for i,p in enumerate(b):
  if p==1:s+=100+PS[i];n+=1;mt+=100
  elif p==2:s+=170+PK[i];n+=1;mt+=170
  elif p==3:s-=100+PS[31-i];n+=1;mt-=100
  elif p==4:s-=170+PK[31-i];n+=1;mt-=170
 s+=mt*(24-n)//96
 return s if w==0 else -s
T={};H=[0]*1024;N=[0];LIM=16000;K=[0]*256
class X(Exception):pass
def sr(b,w,d,a,be,pl,nc):
 N[0]+=1
 if N[0]>LIM:raise X
 if nc>=40:return 0
 mv,cp=gn(b,w)
 if not mv:return-9999+pl
 if d<=0 and not cp:return ev(b,w)
 k=(bytes(b),w,nc);e=T.get(k);tm=0
 if e:
  tm=e[3]
  if e[0]>=d:
   v=e[1]
   if e[2]==0 or e[2]==1 and v>=be or e[2]==2 and v<=a:return v
 mv.sort(key=lambda m:(-(m==tm),-(len(m) if cp else 0),-(m[0]*32+m[-1] in(K[pl*2],K[pl*2+1])),-H[m[0]*32+m[-1]]))
 bs=-99999;bm=mv[0];a0=a
 for m in mv:
  v=-sr(ap(b,m),1-w,d-1,-be,-a,pl+1,0 if cp else nc+1)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=be:
   if not cp:
    H[m[0]*32+m[-1]]+=d*d;K[pl*2+1]=K[pl*2];K[pl*2]=m[0]*32+m[-1]
   if abs(bs)<9000:T[k]=(d,bs,1,bm)
   return bs
 if abs(bs)<9000:T[k]=(d,bs,0 if bs>a0 else 2,bm)
 return bs
def ch(b,w,nc):
 global LIM
 mv,cp=gn(b,w)
 if len(mv)==1:return mv[0]
 bm=mv[0];N[0]=0
 if len(T)>200000:T.clear()
 n=sum(1 for p in b if p)
 LIM=16000 if n>=16 else 22000 if n>=10 else 32000
 for d in range(1,11 if n>=10 else 10):
  mv.sort(key=lambda m:m!=bm)
  try:
   a=-99999
   for m in mv:
    v=-sr(ap(b,m),1-w,d-1,-99999,-a,1,0 if cp else nc+1)
    if v>a:a=v;bm=m
  except X:break
 return bm
F="abcdefgh"
def sq(s):return F[(s%4)*2+(s//4)%2]+str(s//4+1)
def main():
 while True:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   f=g["position"].split()
   b=[".bBwW".find(c) for c in f[0]]
   mv=ch(b,0 if f[1]=="b" else 1,int(f[2]))
   g=P("/move",{"game":g["game"],"move":"".join(sq(s) for s in mv)})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
if __name__=="__main__":main()
