import os,json,urllib.request as q
E=os.environ;U=E.get('MAKEFUN_ENV_URL','');B=20000;N=0;TT={};KI={};HI={}
def sq(f,r):
 return r*4+f//2 if 0<=f<8 and 0<=r<8 else -1
def fr(i):
 r=i//4;return (i%4)*2+(r&1),r
def ds(p):
 return((1,1),(-1,1),(1,-1),(-1,-1))if p.isupper() else((1,1),(-1,1))if p=='b' else((1,-1),(-1,-1))
def jm(b,i,p,t):
 f,r=fr(i);o=[]
 for a,c in ds(p):
  j=sq(f+a,r+c)
  if j<0 or b[j]=='.' or b[j].lower()==p.lower():continue
  k=sq(f+2*a,r+2*c)
  if k<0 or b[k]!='.':continue
  n=b[:];n[j]='.';n[i]='.';n[k]=p
  if p.islower() and((p=='b' and k//4==7)or(p=='w' and k//4==0)):o.append(t+(k,))
  else:
   x=jm(n,k,p,t+(k,));o+=x if x else[t+(k,)]
 return o
def gn(b,s,c=0):
 p=[]
 for i,v in enumerate(b):
  if v!='.'and v.lower()==s:p+=jm(b,i,v,(i,))
 if p or c:return p
 m=[]
 for i,v in enumerate(b):
  if v!='.'and v.lower()==s:
   f,r=fr(i)
   for a,d in ds(v):
    k=sq(f+a,r+d)
    if k>=0 and b[k]=='.':m.append((i,k))
 return m
def ap(b,m):
 n=b[:];p=n[m[0]];n[m[0]]='.'
 for a,z in zip(m,m[1:]):
  if abs(z//4-a//4)==2:
   A=(a%4)*2+(a//4&1);Z=(z%4)*2+(z//4&1);n[(a//4+z//4)*2+(A+Z)//4]='.'
 n[m[-1]]='B' if p=='b'and m[-1]//4==7 else'W' if p=='w'and m[-1]//4==0 else p
 return n
def ev(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if p=='.':continue
  n+=1;f,r=fr(i);v=175 if p.isupper() else 100
  if p.islower():v+=(r if p=='b' else 7-r)*4+(6 if(p=='b' and r==0)or(p=='w' and r==7)else 0)
  v+=3 if 2<=f<=5 else 0
  t+=v if p.lower()=='b' else-v
 t+=t*(24-n)//32
 return t if s=='b' else-t
def sr(b,s,d,a,be,nc,pl):
 global N;N+=1
 if nc>=40 or pl>=400:return 0
 if N>B:return ev(b,s)
 if d<=0:
  v=ev(b,s)
  if v>=be:return v
  a=max(a,v);ms=gn(b,s,1)
  if not ms:
   if not gn(b,s):return -9999+pl
   return a
  ms.sort(key=len,reverse=True)
  for m in ms:
   v=-sr(ap(b,m),'w' if s=='b' else'b',0,-be,-a,0,pl+1)
   if v>=be:return v
   a=max(a,v)
  return a
 k=''.join(b)+s;e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
 ms=gn(b,s)
 if not ms:return -9999+pl
 ao=a;kl=KI.get(d,())
 ms.sort(key=lambda m:10000+100*len(m) if abs(m[1]//4-m[0]//4)==2 else 9000 if m in kl else HI.get(m,0),reverse=True)
 for m in ms:
  c=abs(m[1]//4-m[0]//4)==2;v=-sr(ap(b,m),'w' if s=='b' else'b',d-1,-be,-a,0 if c else nc+1,pl+1)
  if v>=be:
   if not c:
    KI[d]=[m]+[x for x in kl if x!=m][:1];HI[m]=HI.get(m,0)+d*d
   TT[k]=(d,v,1);return v
  a=max(a,v)
 TT[k]=(d,a,0 if a>ao else 2);return a
def rt(b,s,ms,nc,pl):
 global N;N=0;bm=ms[0]
 for d in range(1,40):
  if N>=B:break
  a=-10**9;cm=bm
  for m in ms:
   c=abs(m[1]//4-m[0]//4)==2;v=-sr(ap(b,m),'w' if s=='b' else'b',d-1,-10**9,-a,0 if c else nc+1,pl+1)
   if v>a:a=v;cm=m
  if N<B:bm=cm
  else:break
 return bm
def rq(p,d):
 r=q.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'});return json.load(q.urlopen(r))
def ps(s):
 return tuple((ord(s[i])-97)//2+(int(s[i+1])-1)*4 for i in range(0,len(s),2))
while 1:
 g=rq('/game',{})
 if g.get('status')=='done':break
 if g.get('status')!='your_move':continue
 w=g['position'].split();b=list(w[0]);s=w[1];nc=int(w[2]);pl=g.get('plies',0);ms=[ps(x)for x in g['legal_moves']]
 if not ms:rq('/resign',{'game':g['game']});continue
 m=ms[0] if len(ms)==1 else rt(b,s,ms,nc,pl)
 rq('/move',{'game':g['game'],'move':''.join(chr(97+(x%4)*2+(x//4&1))+str(x//4+1)for x in m)})
