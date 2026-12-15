import bisect, glob
p, = glob.glob('/input/*')
for s in list(open(p))[2::2]:
    d = []
    for x in map(int, s.split()):d[bisect.bisect(d,x-1):bisect.bisect(d,x-1)+1] = x,
    print(len(d),file=open(p.replace('in','out'),'a'))
