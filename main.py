import os
from bisect import*
for f in os.listdir('/input'):
 a=map(int,open('/input/'+f).read().split());next(a);o=''
 for n in a:
  d=[]
  for x in[next(a)for _ in range(n)]:
   j=bisect_left(d,x);d[j:j+1]=x,
  o+=f'{len(d)}\n'
 open('/output/'+f[:-2]+'out','w').write(o)