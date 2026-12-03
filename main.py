import json,os,re
M={'happy':'yay glad','sad':'hug sorry','tired':'nap rest','anxious':'calm safe','angry':'vent rant','excited':'hype eager','lonely':'alone visit','bored':'game quest'}
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
def solve(c):
 n,m,h,g=c.values()
 w={x.lower()for x in W(g)if len(x)>2}
 r=[]
 for l in h:
  if l[:6]=='user: 'and any(len(x)>2 and x.lower()in w for x in W(l[6:])):
   for y in N(l[6:]):
    if y not in r:r.append(y)
 a,b=M[m].split()
 t=n+', '+a+' '+b+''.join(' '+y for y in r)
 p=[l[11:]for l in h if l[:11]=='companion: ']
 while p and[x.lower()for x in W(t)]==[x.lower()for x in W(p[-1])]:t+=' again'
 return{'reply':t,'remember':N(g)}
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
p=I+'/'+os.listdir(I)[0]
json.dump(solve(json.load(open(p))),open(O+'/'+p[len(I)+1:-3]+'.out','w'))
