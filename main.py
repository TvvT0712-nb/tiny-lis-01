import os
from bisect import*
b,=os.listdir('/input')
for n in[*open('/input/'+b)][2::2]:
 a=[]
 for i in map(int,n.split()):a[(x:=bisect(a,i-1)):x+1]=i,
 print(len(a),file=open('/output/'+b[:-2]+'out','a'))