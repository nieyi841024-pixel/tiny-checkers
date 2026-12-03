import json,os,sys,urllib.request as R
U=os.getenv("MAKEFUN_ENV_URL") or sys.exit()
F="abcdefgh";DS=((0,1),(2,3),(0,1,2,3))
S=[-1]*128;J=[(-1,-1)]*128;P=[0]*32;Q=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=1-d//2*2;b=1-d%2*2;x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   S[q*4+d]=x*4+(y>>1)
   if 0<=r+2*a<8 and 0<=f+2*b<8:J[q*4+d]=((r+2*a)*4+((f+2*b)>>1),S[q*4+d])
 v=[0,0,2,4,7,11,16,0][r]
 if 1<r<6 and 1<f<6:v+=3
 if 0<r<7 and f%7==0:v-=1
 if r==0:v+=int("00804080"[f])
 P[q]=v;Q[q]=3*(min(f,7-f)+min(r,7-r))-6
V=130;G=100000;T={};L=[0]*16;H=[0.]*1024;N=[0];M=15000
class A(Exception):pass
def i(m):
 c=m[1].bit_count()
 return (m[0]&31)*32+((m[0]>>(5*(c or 1)))&31)
def j(a,b,c,d,e,f,g,h,i):
 ds=DS[g*2 or h];n=0
 for k in ds:
  l,m=J[a*4+k]
  if l>=0 and not d>>l&1 and e>>m&1:
   n=1;o=f|(1<<m)
   if not g and (l>>2)==7-7*h:i.append((b|(l<<c),o,1))
   else:j(l,b|(l<<c),c+5,d&~(1<<m),e&~(1<<m),o,g,h,i)
 if not n and f:i.append((b,f,0))
def g(B,W,K,s):
 u=B if s==0 else W;t=W if s==0 else B;o=B|W;z=[];m=u
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b
  j(q,q,5,o&~b,t,0,K>>q&1,s,z)
 if z:return z
 m=u
 while m:
  b=m&-m;q=b.bit_length()-1;m^=b
  k=K>>q&1;ds=DS[k*2 or s]
  for d in ds:
   v=S[q*4+d]
   if v>=0 and not o>>v&1:z.append((q|(v<<5),0,1 if not k and (v>>2)==7-7*s else 0))
 return z
def y(B,W,K,s,q,m):
 p,c,r=m;f=p&31;t=(p>>(5*(c.bit_count() or 1)))&31
 if s==0:X=(B^(1<<f))|(1<<t);Y=W&~c
 else:Y=(W^(1<<f))|(1<<t);X=B&~c
 Z=K&~c
 if K>>f&1:Z^=(1<<f)|(1<<t)
 elif r:Z|=1<<t
 return X,Y,Z,1-s,0 if c else q+1
def e(B,W,K,s):
 t=0;v=0
 for m,sg in ((B,1),(W,-1)):
  while m:
   b=m&-m;q=b.bit_length()-1;m^=b
   qq=q if sg>0 else 31-q
   if K>>q&1:t+=sg*V;v+=sg*Q[qq]
   else:t+=sg*100;v+=sg*P[qq]
 n=(B|W).bit_count();u=t+v+t*(24-n)//96
 return u if s==0 else -u
def o(ms,tm,r):
 k0=L[r]
 return sorted(ms,key=lambda m:-(m[1].bit_count()*100+100*m[2]+H[i(m)]+1000000*(m==tm)+5000*(m==k0)))
def w(B,W,K,s,q,l,a,b):
 N[0]+=1
 if N[0]>M:raise A
 if q>=40 or l>=400:return 0
 ms=g(B,W,K,s)
 if not ms:return -G+l
 st=e(B,W,K,s)
 if st>=b:return b
 a=max(a,st)
 if ms[0][1]:
  ms.sort(key=lambda m:-m[1].bit_count())
  for m in ms:
   X,Y,Z,ns,nq=y(B,W,K,s,q,m)
   sc=-w(X,Y,Z,ns,nq,l+1,-b,-a)
   if sc>=b:return b
   a=max(a,sc)
 return a
def z(B,W,K,s,q,l,d,a,b,r):
 N[0]+=1
 if N[0]>M:raise A
 if q>=40 or l>=400:return 0
 k=(B,W,K,s);e2=T.get(k);tm=None
 if e2 and e2[0]>=d:
  sc,fl,tm=e2[1],e2[2],e2[3]
  if fl==1 or fl==2 and sc>=b or fl==3 and sc<=a:return sc
 if d<=0:return w(B,W,K,s,q,l,a,b)
 ms=g(B,W,K,s)
 if not ms:return -G+l
 ms=o(ms,tm,r);bs=-G;bm=ms[0];al=a
 for m in ms:
  X,Y,Z,ns,nq=y(B,W,K,s,q,m)
  sc=-z(X,Y,Z,ns,nq,l+1,d-1,-b,-al,r+1)
  if sc>bs:bs=sc;bm=m
  al=max(al,sc)
  if al>=b:
   if not m[1]:L[r]=m;H[i(m)]+=d*d
   break
 fl=1+(bs<=a)*2+(bs>=b)
 T[k]=(d,bs,fl,bm)
 return bs
def x(B,W,K,s,q,l):
 ms=g(B,W,K,s)
 if len(ms)==1:return ms[0]
 best=ms[0]
 for d in range(2,13):
  N[0]=0
  try:
   bs=-G;al=-G;tm=T.get((B,W,K,s))
   for m in o(ms,tm[3] if tm else None,0):
    X,Y,Z,ns,nq=y(B,W,K,s,q,m)
    sc=-z(X,Y,Z,ns,nq,l+1,d-1,-G,-al,1)
    if sc>bs:bs=sc;best=m
    al=max(al,sc)
  except A:break
 return best
def u(p,b):
 return json.load(R.urlopen(R.Request(U+p,json.dumps(b).encode(),{"content-type":"application/json"})))
def v(B,W,K,s,m):
 p,c,r=m;f=p&31;o=(B|W)&~(1<<f);t=W if s==0 else B;g=K>>f&1;q=f;h2=[q]
 if not c:h2.append((p>>5)&31)
 else:
  n=c
  while n:
   ds=DS[g*2 or s]
   for d in ds:
    l,mid=J[q*4+d]
    if l>=0 and n>>mid&1 and not o>>l&1:
     h2.append(l);n&=~(1<<mid);q=l
     if not g and (l>>2)==7-7*s:n=0
     break
 return "".join(F[a%4*2+a//4%2]+str(a//4+1) for a in h2)
while True:
 g2=u("/game",{})
 if g2["status"]=="done":break
 while g2["status"]=="your_move":
  A1,B1,C1=g2["position"].split();B=W=K=0
  for n,D in enumerate(A1):
   if D!=".":
    (B:=B|1<<n) if D in "bB" else (W:=W|1<<n)
    if D.isupper():K|=1<<n
  s=0 if B1=="b" else 1
  mv=v(B,W,K,s,x(B,W,K,s,int(C1),g2["plies"]));lm=g2["legal_moves"]
  if mv not in lm:mv=lm[0]
  g2=u("/move",{"game":g2["game"],"move":mv})
