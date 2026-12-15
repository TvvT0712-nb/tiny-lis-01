import bisect, glob
a, = glob.glob('/input/*')
for n in list(open(a))[2: : 2]:
    d = []
    for n in map(int, n.split()):d[bisect.bisect(d, n - 1): bisect.bisect(d, n - 1) + 1] = n,
    print(len(d), file = open(a.replace('in','out'),'a'))