import os
from bisect import*
for f in os.listdir('/input'):
 i=map(int,open('/input/'+f).read().split());d='';t=[]
 for _ in[0]*next(i):
  for _ in[0]*next(i):x=next(i);t[(j:=bisect_left(t,x)):j+1]=x,
  d+=f'{len(t)}\n';t=[]
 open('/output/'+f[:-2]+'out','w').write(d)
