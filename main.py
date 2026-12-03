import json,os,re
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'together','bored':'game'}
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f))
n,m,h,g=d['name'],d['mood'],d['history'],d['message']
s={w.lower()for w in W(g)if len(w)>2}
r=[]
for l in[h[6:]for h in h if h[:6]=='user: ']:
 if any(len(w)>2 and w.lower()in s for w in W(l)):r+=[x for x in N(l)if x not in r]
t=' and '.join(r)
p=f"Oh {n}, {M[m]}! "+(f"I remember {t}, and I'm here for you."if r else"I'm here for you, tell me more.")
o=N(g)
os.makedirs('/output',exist_ok=True)
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':[' '.join(o)]if o else[]})+'\n')
