import json,os,sys,urllib.request as u
N=['abcdefgh'[2*k+r%2]+str(r+1)for r in range(8)for k in range(4)]
J=[];S=[];M=[-1]*1024
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2;j=[];s=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y,z,w=r+a,f+b,r+2*a,f+2*b
  if 0<=z<8 and 0<=w<8:j.append((x*4+y//2,z*4+w//2,a));M[i*32+z*4+w//2]=x*4+y//2
  if 0<=x<8 and 0<=y<8:s.append((x*4+y//2,a))
 J.append(j);S.append(s)
P=[0,1,2,4,6,9,13,30]
K=[int(c)*2 for c in '01211343245413430121134324541343']
V=[[0]*32 for _ in range(5)]
for i in range(32):
 V[3][i]=100+P[i//4];V[4][i]=275+K[i];V[1][i]=-100-P[7-i//4];V[0][i]=-275-K[31-i]
Z=[[0]*32 for _ in range(5)];x=12345
for c in range(5):
 for i in range(32):x^=x<<13;x^=x>>7;x^=x<<17;x&= (1<<64)-1;Z[c][i]=x
E=[0];O=[24];H=[0]
def C(b,i,p,s,h,v,o):
 z=0
 for m,l,d in J[i]:
  q=b[m]
  if q*s<0 and not b[l] and(abs(p)==2 or d==s):
   z=1;b[m]=0;b[i]=0;b[l]=p;h.append(l)
   if(p==1 and l//4==7)or(p==-1 and l//4==0):o.append((-(v+abs(q))*10-5,tuple(h)))
   else:C(b,l,p,s,h,v+abs(q),o)
   h.pop();b[m]=q;b[i]=p;b[l]=0
 if not z and len(h)>1:o.append((-v*10,tuple(h)))
def W(b,s):
 o=[]
 for i in range(32):
  if b[i]*s>0:C(b,i,b[i],s,[i],0,o)
 return o
def G(b,s):
 o=W(b,s)
 if o:return o
 for i in range(32):
  p=b[i]
  if p*s>0:
   for l,d in S[i]:
    if not b[l] and(abs(p)==2 or d==s):o.append((-(5 if(p==1 and l//4==7)or(p==-1 and l//4==0)else 0),(i,l)))
 return o
def D(b,m):
 p=b[m[0]];b[m[0]]=0;E[0]-=V[p+2][m[0]];H[0]^=Z[p+2][m[0]];c=[]
 for a,z in zip(m,m[1:]):
  k=M[a*32+z]
  if k>=0:
   q=b[k]
   if q:c.append((k,q));b[k]=0;E[0]-=V[q+2][k];H[0]^=Z[q+2][k];O[0]-=1
 w=(p==1 and m[-1]//4==7)or(p==-1 and m[-1]//4==0);n=p*2 if w else p;b[m[-1]]=n;E[0]+=V[n+2][m[-1]];H[0]^=Z[n+2][m[-1]]
 return c,w
def U(b,m,c,w):
 p=b[m[-1]];b[m[-1]]=0;E[0]-=V[p+2][m[-1]];H[0]^=Z[p+2][m[-1]];o=p//2 if w else p;b[m[0]]=o;E[0]+=V[o+2][m[0]];H[0]^=Z[o+2][m[0]]
 for k,q in c:b[k]=q;E[0]+=V[q+2][k];H[0]^=Z[q+2][k];O[0]+=1
T={};Y=[0];B=5000;L=[[0,0]for _ in range(64)];I=[[0]*32 for _ in range(32)]
class A(Exception):pass
def Q(b,s,a,e,p,q):
 if q>=40:return 0
 v=s*E[0]*(32+max(0,24-O[0]))//32
 if v>=e:return v
 if v>a:a=v
 if p>16:return a
 m=W(b,s)
 if not m:return a
 m.sort()
 for _,x in m:
  c,w=D(b,x);Y[0]+=1
  if Y[0]>B:raise A
  v=-Q(b,-s,-e,-a,p+1,0);U(b,x,c,w)
  if v>a:a=v
  if a>=e:return a
 return a
def F(b,s,d,a,e,p,q):
 if q>=40:return 0
 Y[0]+=1
 if Y[0]>B:raise A
 if d<=0:return Q(b,s,a,e,p,q)
 k=(H[0],s,d,q);t=T.get(k)
 if t:
  f,v,_=t
  if f==0:return v
  if f==1 and v>=e:return v
  if f==2 and v<=a:return v
 m=G(b,s)
 if not m:return -1000000+p
 for j,(k2,mm) in enumerate(m):
  if t and t[2] is not None and mm==t[2]:m[j]=(k2-200000,mm)
  elif mm==L[p][0] or mm==L[p][1]:m[j]=(k2-100000,mm)
  else:m[j]=(k2-I[mm[0]][mm[-1]]//16,mm)
 m.sort()
 x=None;v=-1000000;o=a
 for _,z in m:
  c,w=D(b,z);v2=-F(b,-s,d-1,-e,-a,p+1,0 if c else q+1);U(b,z,c,w)
  if v2>v:v=v2;x=z
  if v>a:a=v
  if a>=e:
   if len(z)==2 and abs(z[0]//4-z[1]//4)==1:
    if L[p][0]!=z:L[p][1]=L[p][0];L[p][0]=z
    I[z[0]][z[-1]]+=d*d
   break
 T[k]=(1 if v>=e else 2 if v<=o else 0,v,x)
 return v
def R(b,s,q):
 T.clear();E[0]=sum(V[q2+2][i]for i,q2 in enumerate(b));O[0]=sum(1 for q2 in b if q2);H[0]=0
 for i,q2 in enumerate(b):
  if q2:H[0]^=Z[q2+2][i]
 m=G(b,s)
 if len(m)==1:return m[0][1]
 n=list(b);e0=E[0];o0=O[0];h0=H[0];w=m[0][1]
 for d in range(1,15):
  try:
   Y[0]=0;F(b,s,d,-1000000,1000000,0,q)
   t=T.get((H[0],s,d,q))
   if t and t[2]:w=t[2]
  except A:
   b[:]=n;E[0]=e0;O[0]=o0;H[0]=h0;break
 return w
X=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
def p(a,d):
 r=u.Request(X+a,data=json.dumps(d).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r)as x:return json.load(x)
 except Exception as e:sys.exit(e)
while 1:
 g=p("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  z=g["position"].split();b=[{'b':1,'B':2,'w':-1,'W':-2}.get(c,0)for c in z[0]]
  m=R(b,1 if g["colour"]=="black" else -1,int(z[2]))
  g=p("/move",{"game":g["game"],"move":"".join(N[i]for i in m)})
