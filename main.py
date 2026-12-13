import os
from bisect import*
f,=os.listdir('/input')
for s in[*open('/input/'+f)][2::2]:
 t=[ ]
 for v in map(int,s.split()):t[(j:=bisect(t,v-1)):j+1]=v,
 print(len(t) ,file=open('/output/'+f[:-2]+'out','a'))