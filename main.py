import json,os,re
def W(s):return re.findall(r'[^\W_]+',s)
def N(s):return[w for w in W(s)if w[0].isupper()and w!='I']
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=[x for x in os.listdir(I)if x.endswith('.in')][0]
d=json.load(open(I+'/'+f,encoding='utf-8'))
m={w.lower()for w in W(d['message'])if len(w)>2}
r=[]
for h in d['history']:
 if h.startswith('user:')and any(len(w)>2 and w.lower()in m for w in W(h[6:])):
  for n in N(h[6:]):
   if n not in r:r.append(n)
M='happy yay wonderful delighted celebrate glad sunshine;sad sorry hug comfort gentle tissues heart;tired rest nap cozy recharge cheer pillow;anxious breathe steady safe calm slowly grounded;angry vent unfair fuming rant frustrating steam;excited thrilling buzzing woohoo eager ecstatic hype;lonely company together friend beside alone visit;bored game puzzle adventure explore riddle quest'
w=[x.split()for x in M.split(';')if x.split()[0]==d['mood']][0][1]
p=d['name']+', '+w+'! '+(('I remember '+', '.join(r)+'.')if r else 'tell me more.')
c=[h[11:]for h in d['history']if h.startswith('companion:')]
if c and[w.lower()for w in W(p)]==[w.lower()for w in W(c[-1])]:p+=' again'
s=[]
for n in N(d['message']):
 if n not in s:s.append(n)
os.makedirs(O,exist_ok=True)
open(O+'/'+f[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':p,'remember':[', '.join(s)]if s else[]},ensure_ascii=False))
