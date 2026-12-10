import os;from bisect import*
i=os.getenv('MAKEFUN_INPUT_DIR','/input')
os.chdir(i)
f=os.listdir()[0]
w=open(i[:-5]+'output/'+f[:-2]+'out','w')
d=map(int,open(f).read().split())
for _ in[0]*next(d):
 a=[]
 for _ in[0]*next(d):x=next(d);a[(k:=bisect_left(a,x)):k+1]=x,
 print(len(a),file=w)
