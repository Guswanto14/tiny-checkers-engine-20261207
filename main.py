import json,os,sys,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
F=[2*(i%4)+(i//4&1) for i in range(32)]
N=["abcdefgh"[F[i]]+str(i//4+1)for i in range(32)]
Q=dict(zip(N,range(32)))
DR=(1,1,-1,-1);DF=(-1,1,-1,1)
S,J=([[-1]*4 for _ in range(32)]for _ in range(2))
W=[[-1]*32 for _ in range(32)]
for i in range(32):
 for d in range(4):
  r,f=i//4+1+DR[d],F[i]+DF[d]
  if 1<=r<=8 and 0<=f<8:S[i][d]=(r-1)*4+f//2
for i in range(32):
 for d in range(4):
  j=S[i][d]
  if j>=0:J[i][d]=S[j][d]
  if J[i][d]>=0:W[i][J[i][d]]=j
A=[i//4*8+12*(i<4)+5*(12<=i<24 and 1<F[i]<6)for i in range(32)]
K=[12-abs(2*F[i]-7)-abs(i//4-3.5)*2 for i in range(32)]
def E(b,s):
 t=0
 for i,p in enumerate(b):
  if p==1:t+=100+A[i]
  elif p==2:t+=300+K[i]
  elif p==-1:t-=100+A[31-i]
  elif p==-2:t-=300+K[31-i]
 return t*s
D=((0,1,2,3),(2,3),(),(0,1),(0,1,2,3))
def w(p):
 return len(p)>2 or abs(p[1]-p[0])>6
def _J(b,i,s,path,out):
 p=b[i]
 for d in D[p+2]:
  m,j=S[i][d],J[i][d]
  if m>=0 and j>=0 and b[m]*s<0 and b[j]==0:
   q=b[m];b[m]=0;b[i]=0;b[j]=p
   if p==s and(j>=28 if s==1 else j<4):
    b[j]=2*s;out.append(path+(j,))
   else:
    n=len(out);_J(b,j,s,path+(j,),out)
    if len(out)==n:out.append(path+(j,))
   b[j]=0;b[m]=q;b[i]=p
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:_J(b,i,s,(i,),c)
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in D[p+2]:
    j=S[i][d]
    if j>=0 and b[j]==0:o.append((i,j))
 return o
def Y(b,path):
 n=list(b);p=n[path[0]];n[path[0]]=0
 for a,c in zip(path,path[1:]):
  m=W[a][c]
  if m>=0:n[m]=0
 if p==1 and path[-1]>=28:p=2
 elif p==-1 and path[-1]<4:p=-2
 n[path[-1]]=p
 return n
def B(z):
 w=z.split();m={".":0,"b":1,"B":2,"w":-1,"W":-2}
 return[m[c]for c in w[0]],1 if w[1]=="b" else-1,int(w[2])
X=Exception
C=[0,25000]
T={};L={};I={}
def O(b,s,moves,t,y=0):
 def k(path):
  v=-sum(abs(b[W[a][c]])*100 for a,c in zip(path,path[1:])if W[a][c]>=0)
  if path==t:v-=10000
  if b[path[0]]==s and(path[-1]>=28 if s==1 else path[-1]<4):v-=500
  if path in L.get(y,()):v-=800
  v-=min(I.get((path[0],path[-1]),0),700)
  return v
 moves.sort(key=k);return moves
def V(b,s,a,be,q,n):
 C[0]+=1
 if C[0]>C[1]:raise X
 if n>=40:return 0
 t=E(b,s)
 if t>=be:return be
 if t>a:a=t
 if q<=0:return a
 m=G(b,s)
 if not m:return-100000
 if not any(w(x)for x in m):return a
 for x in O(b,s,m,None):
  v=-V(Y(b,x),-s,-be,-a,q-1,0)
  if v>=be:return be
  if v>a:a=v
 return a
def Z(b,s,d,a,be,y,n):
 C[0]+=1
 if C[0]>C[1]:raise X
 if n>=40:return 0
 k=(tuple(b),s,d,n);t=T.get(k);tm=None
 if t:
  tm=t[3]
  if t[0]>=d:
   if t[1]==0:return t[2]
   if t[1]==1 and t[2]>=be:return be
   if t[1]==2 and t[2]<=a:return a
 m=G(b,s)
 if not m:return-100000+y
 if d<=0:return V(b,s,a,be,12,n)
 m=O(b,s,m,tm,y)
 bs=-10**9;bm=m[0];a0=a
 for n,x in enumerate(m):
  q=Y(b,x);o=0 if w(x)else n+1
  if n==0:v=-Z(q,-s,d-1,-be,-a,y+1,o)
  else:
   v=-Z(q,-s,d-1,-a-1,-a,y+1,o)
   if a<v<be:v=-Z(q,-s,d-1,-be,-a,y+1,o)
  if v>bs:bs=v;bm=x
  if v>a:a=v
  if a>=be:
   if not w(x):
    l=L.setdefault(y,[])
    if x not in l:l.insert(0,x);del l[2:]
    h=(x[0],x[-1]);I[h]=I.get(h,0)+d*d
   break
 f=2 if bs<=a0 else(1 if bs>=be else 0)
 if len(T)<2e5:T[k]=(d,f,bs,bm)
 return bs
def H(b,s,legal,n):
 if len(legal)==1:return legal[0]
 p=[tuple(Q[mv[i:i+2]]for i in range(0,len(mv),2))for mv in legal]
 bs=p[0];C[0]=0
 for d in range(1,13):
  try:
   sc=[];a=-10**9
   for n,x in enumerate(p):
    q=Y(b,x);o=0 if w(x)else n+1
    if n==0:v=-Z(q,-s,d-1,-10**9,10**9,1,o)
    else:
     v=-Z(q,-s,d-1,-a-1,-a,1,o)
     if v>a:v=-Z(q,-s,d-1,-10**9,-a,1,o)
    sc.append((v,x))
    if v>a:a=v
   sc.sort(key=lambda z:-z[0]);p=[s[1]for s in sc];bs=p[0]
  except X:break
 return"".join(N[i]for i in bs)
def P(p,body):
 q=urllib.request.Request(U+p,data=json.dumps(body).encode())
 try:
  with urllib.request.urlopen(q)as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(e.code)
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,s,n=B(g["position"])
  g=P("/move",{"game":g["game"],"move":H(b,s,g["legal_moves"],n)})
