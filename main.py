import json,os,sys,urllib.request as u
E=os.environ['MAKEFUN_ENV_URL']
ST=[[-1]*4 for _ in range(32)];JU=[[-1]*4 for _ in range(32)];MI=[[-1]*32 for _ in range(32)];NM=['']*32
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);NM[i]=chr(97+f)+str(r+1)
 for d,(a,b) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:ST[i][d]=x*4+(y>>1)
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8: JU[i][d]=x*4+(y>>1);MI[i][JU[i][d]]=ST[i][d]
DR=[0,range(2),range(4),range(2,4),range(4)]
RB=[6,2,6,12,20,30,44,0];CE=[0,4,8,12,12,8,4,0];VM=[0]*32;VK=[0]*32
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);VM[i]=100+RB[r]+(2 if 2<=f<6 else 0);VK[i]=175+CE[r]+CE[f]
ND=[0];TT={};KI=[[None,None] for _ in range(64)];HI={}
class AB(Exception):pass
def pm(s):
 p=tuple((ord(s[i+1])-49)*4+((ord(s[i])-97)>>1) for i in range(0,len(s),2))
 return p,tuple(MI[a][b] for a,b in zip(p,p[1:]) if abs((b>>2)-(a>>2))==2)
def gc(b,i,p,P,c,o,s):
 a=0
 for d in DR[p]:
  m=ST[i][d];l=JU[i][d]
  if m>=0 and l>=0 and b[l]==0:
   q=b[m]
   if q and (q>2 if s==0 else q<3):
    a=1;b[m]=0;b[i]=0;b[l]=p
    if p==1 and l>27 or p==3 and l<4:o.append((P+(l,),c+(m,)))
    else:gc(b,l,p,P+(l,),c+(m,),o,s)
    b[l]=0;b[i]=p;b[m]=q
 if not a and c:o.append((P,c))
def gn(b,s,z=0):
 c=[]
 for i,p in enumerate(b):
  if p and (p<3 if s==0 else p>2):gc(b,i,p,(i,),(),c,s)
 if c or z:return c
 q=[]
 for i,p in enumerate(b):
  if p and (p<3 if s==0 else p>2):
   for d in DR[p]:
    m=ST[i][d]
    if m>=0 and b[m]==0:q.append(((i,m),()))
 return q
def mk(b,m):
 P,c=m;v=b[P[0]];t=[]
 for x in c:t.append(b[x]);b[x]=0
 b[P[0]]=0;w=(v==1 and P[-1]>27) or (v==3 and P[-1]<4)
 if w:v+=1
 b[P[-1]]=v
 return v,t,w
def um(b,m,u):
 P,c=m;v,t,w=u;b[P[-1]]=0;b[P[0]]=v-w
 for x,q in zip(c,t):b[x]=q
def ev(b):
 s=n=0
 for i,p in enumerate(b):
  if p:s+=(VM[i],VK[i],-VM[31-i],-VK[31-i])[p-1];n+=1
 return s+s*(24-n)//32
def od(v,t,s,p):
 k1,k2=KI[p] if p<64 else (None,None)
 def f(m):
  x=m[0]
  if t and x==t[0]:return(0,0)
  if x==k1:return(1,0)
  if x==k2:return(1,1)
  if m[1]:return(2,-len(m[1]))
  return(3,-HI.get((s,x[0],x[-1]),0))
 return sorted(v,key=f)
def sr(b,s,d,a,y,q,p):
 ND[0]+=1
 if ND[0]>30000:raise AB
 if q>=40:return 0
 k=(bytes(b),s,q);z=TT.get(k);t=None
 if z and z[0]>=d:
  if z[2]==0:return z[1]
  if z[2]==1 and z[1]>a:a=z[1]
  elif z[2]==2 and z[1]<y:y=z[1]
  if a>=y:return z[1]
  t=z[3]
 if d<=0:return qu(b,s,a,y,q,p)
 v=gn(b,s)
 if not v:return -100000+p
 v=od(v,t,s,p);B=-10**9;m=None;A=a
 for x in v:
  u=mk(b,x);w=-sr(b,1-s,d-1,-y,-A,0 if x[1] else q+1,p+1);um(b,x,u)
  if w>B:B=w;m=x
  if w>A:A=w
  if A>=y:
   if not x[1] and p<64:
    if KI[p][0]!=x[0]:KI[p][1]=KI[p][0];KI[p][0]=x[0]
    HI[(s,x[0][0],x[0][-1])]=HI.get((s,x[0][0],x[0][-1]),0)+d*d
   break
 if len(TT)>300000:TT.clear()
 if abs(B)<99000:TT[k]=(d,B,1 if B>=y else 2 if B<=a else 0,m)
 return B
def qu(b,s,a,y,q,p):
 ND[0]+=1
 if ND[0]>30000:raise AB
 if q>=40:return 0
 v=ev(b);w=v if s==0 else -v
 if w>=y:return y
 if w>a:a=w
 c=gn(b,s,1)
 if not c:return a
 for x in od(c,None,s,99):
  u=mk(b,x);t=-qu(b,1-s,-y,-a,0,p+1);um(b,x,u)
  if t>a:a=t
  if a>=y:break
 return a
def ch(p,L):
 f,t,c=p.split();b=[0]*32
 for i,h in enumerate(f):b[i]='.bBwW'.index(h)
 s=0 if t=='b' else 1;q=int(c);m=[pm(x) for x in L]
 if len(m)==1:return L[0]
 ND[0]=0;best=None
 try:
  for d in range(1,12):
   cur=None;a=-10**9
   for x in od(m,TT.get((bytes(b),s,q),(0,0,0,None))[3],s,0):
    u=mk(b,x);v=-sr(b,1-s,d-1,-10**9,-a,0 if x[1] else q+1,1);um(b,x,u)
    if v>a:a=v;cur=x
   best=cur
 except AB:pass
 return ''.join(NM[x] for x in (best or m[0])[0])
def po(p,y):
 q=u.Request(E+p,data=json.dumps(y).encode(),headers={'content-type':'application/json'})
 try:
  with u.urlopen(q) as z:return json.load(z)
 except Exception as v:sys.exit(v)
while True:
 g=po('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':g=po('/move',{'game':g['game'],'move':ch(g['position'],g['legal_moves'])})
