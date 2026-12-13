import os
def f(s):
 a=s.split();i=1;o=[]
 while i<len(a):
  r,c=map(int,a[i:i+2]);i+=2;c+=1;g='#'.join(a[i:i+r])+'#'*c;i+=r
  d={g.find('S'):0};q=[*d]
  for x in q:
   for y in x-1,x+1,x-c,x+c:
    if y not in d and g[y:y+1]>'#':d[y]=d[x]+1;q+=y,
  o+=str(d.get(g.find('E'),-1)),
 return'\n'.join(o)
E=os.getenv;I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output')
p=os.path.isdir(I)and[x for x in os.listdir(I)if x[-3:]=='.in']
if p:os.umask(0);os.makedirs(O,exist_ok=1);[open(O+'/'+x[:-3]+'.out','w').write(f(open(I+'/'+x).read())+'\n')for x in p]
else:print(f(open(0).read()))
