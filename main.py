import json as j,os,urllib.request as h
U=os.environ["MAKEFUN_ENV_URL"]
class X(Exception):pass
I=10**6;M=90000;N=0;TT={};NB=9000
S=[-1]*128;J=[-1]*128;P=[0]*32;K=[0]*32
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);P[s]=[4,2,5,8,11,14,19,26][r]+(3 if 2<=f<=5 else 0);K[s]=7-int(abs(f-3.5)+abs(r-3.5))
 for d,(a,b) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))):
  x=r+a;y=f+b;S[s*4+d]=x*4+(y>>1) if 0<=x<8 and 0<=y<8 else -1
for s in range(128):
 m=S[s];J[s]=S[m*4+s%4] if m>=0 else -1
T=(0,[100+x for x in P],[175+x for x in K],[-100-x for x in P[::-1]],[-175-x for x in K[::-1]])
V=(0,100,175,100,175);D=((0,1),(0,1,2,3),(2,3),(0,1,2,3))
def E(B,w):
 s=sum(T[p][i] for i,p in enumerate(B) if p)
 return s if w<1 else -s
def Q(n):return (ord(n[1])-49)*4+((ord(n[0])-97)>>1)
def W(i):return "abcdefgh"[(i&3)*2+((i>>2)&1)]+str((i>>2)+1)
def R(p):
 w=p.split();return [0 if c=='.' else 'bBwW'.index(c)+1 for c in w[0]],1-(w[1]=='b'),int(w[2])
def Y(B,s,p,w,ph,v,o):
 f=(3,4) if w<1 else (1,2);a=False
 for d in D[p-1]:
  m=S[s*4+d];l=J[s*4+d]
  if m>=0 and B[m] in f and l>=0 and B[l]==0:
   a=True;c=B[m];B[s]=0;B[m]=0;z=(p==1 and l>=28) or (p==3 and l<4);B[l]=p+1 if z else p
   if z:o.append((v+V[c],ph+(l,)))
   else:Y(B,l,p,w,ph+(l,),v+V[c],o)
   B[l]=0;B[m]=c;B[s]=p
 if not a and len(ph)>1:o.append((v,ph))
def G(B,w,c=False):
 e=(1,2) if w<1 else (3,4);a=[];m=[]
 for s in range(32):
  p=B[s]
  if p not in e:continue
  t=[];Y(B,s,p,w,(s,),0,t)
  if t:a+=t;continue
  if c:continue
  for d in D[p-1]:
   x=S[s*4+d]
   if x>=0 and B[x]==0:m.append((20 if (p==1 and x>=28) or (p==3 and x<4) else 0,(s,x)))
 return a if a else m
def H(B,w):
 e=(1,2) if w<1 else (3,4)
 for s in range(32):
  p=B[s]
  if p not in e:continue
  for d in D[p-1]:
   x=S[s*4+d]
   if x>=0 and B[x]==0:return 1
 return 0
def F(B,v):
 p=B[v[0]];B[v[0]]=0;c=[]
 for x,y in zip(v,v[1:]):
  if abs(y-x)>6:
   m=(x+y)//2;c.append((m,B[m]));B[m]=0
 l=v[-1];B[l]=p+1 if (p==1 and l>=28) or (p==3 and l<4) else p
 return (p,c)
def Z(B,v,u):
 p,c=u;B[v[-1]]=0
 for m,q in c:B[m]=q
 B[v[0]]=p
def q(B,a,b,w,pl,nc,tt):
 global N;N+=1
 if N>NB:raise X
 if nc>=40 or tt>=400:return 0
 s=E(B,w)
 if s>=b:return b
 if s>a:a=s
 m=G(B,w,1)
 if not m:return a if H(B,w) else -M+pl
 m.sort(reverse=True)
 for k,v in m:
  u=F(B,v);r=-q(B,-b,-a,1-w,pl+1,0,tt+1);Z(B,v,u)
  if r>=b:return b
  if r>a:a=r
 return a
def s(B,d,a,b,w,pl,nc,tt):
 global N;N+=1
 if N>NB:raise X
 if nc>=40 or tt>=400:return 0
 if d<=0:return q(B,a,b,w,pl,nc,tt)
 k=(bytes(B),w);e=TT.get(k)
 if e and e[0]>=d:
  v,f=e[1],e[2]
  if f==0:return v
  if f==1 and v>=b:return v
  if f==2 and v<=a:return v
 m=G(B,w)
 if not m:return -M+pl
 m.sort(reverse=True)
 if e:
  y=e[3]
  for i,n in enumerate(m):
   if n[1]==y:m.insert(0,m.pop(i));break
 o=-I;bm=None;fl=2
 for kk,v in m:
  u=F(B,v);r=-s(B,d-1,-b,-a,1-w,pl+1,0 if kk>=100 else nc+1,tt+1);Z(B,v,u)
  if r>o:o=r;bm=v
  if r>a:a=r;fl=0
  if a>=b:fl=1;break
 TT[k]=(d,o,fl,bm)
 return o
def C(B,v):
 r=0
 for x,y in zip(v,v[1:]):
  if abs(y-x)>6:r+=V[B[(x+y)//2]]
 return r
def best(B,w,L,p,n):
 global N,NB
 if len(L)==1:return L[0]
 if len(TT)>150000:TT.clear()
 NB=2250 if p>200 else 4500 if p>120 else 9000
 m=[tuple(Q(x[k:k+2]) for k in range(0,len(x),2)) for x in L]
 N=0;bt=m[0];o=sorted(m,key=lambda v:-C(B,v))
 for d in range(1,13):
  try:
   bv=-I;cu=None;a=-I
   for v in o:
    u=F(B,v);r=-s(B,d-1,-I,-a,1-w,1,0 if C(B,v) else n+1,p+1);Z(B,v,u)
    if r>bv:bv=r;cu=v
    if r>a:a=r
   bt=cu;o=[bt]+[v for v in o if v!=bt]
   if bv>=M-1000:break
  except X:break
 return "".join(W(x) for x in bt)
def post(p,body):
 r=h.Request(U+p,data=j.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with h.urlopen(r) as z:return j.load(z)
 except h.HTTPError:return None
while 1:
 g=post("/game",{})
 if not g or g.get("status")=="done":break
 while g and g.get("status")=="your_move":
  B,w,nc=R(g["position"]);mv=best(B,w,g["legal_moves"],g["plies"],nc);z=post("/move",{"game":g["game"],"move":mv})
  if not z:z=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
  g=z
