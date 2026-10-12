from collections import defaultdict
from fractions import Fraction

def rgs_partitions(n, max_blocks=None):
    a=[0]*n
    def rec(i,m):
        if i==n:
            yield tuple(a); return
        upper=m+1
        if max_blocks is not None: upper=min(upper,max_blocks-1)
        for v in range(upper+1):
            a[i]=v
            yield from rec(i+1,max(m,v))
    yield from rec(1,0)

def metrics(n,lab):
    N=1<<n; blocks=max(lab)+1
    fibers=[[] for _ in range(blocks)]
    for x,q in enumerate(lab): fibers[q].append(x)
    # optimal Hamming total errors
    total=0
    for F in fibers:
        for i in range(n):
            ones=sum((x>>i)&1 for x in F)
            total += min(ones,len(F)-ones)
    E=Fraction(total,n*N)
    ds=[]
    for i in range(n):
        correct=0
        for F in fibers:
            cnt=defaultdict(int)
            for x in F: cnt[lab[x^(1<<i)]]+=1
            correct += max(cnt.values())
        ds.append(Fraction(N-correct,N))
    return blocks,E,tuple(ds),max(ds),sum(ds,Fraction(0))

for n in [2,3]:
    N=1<<n; rec=[]
    for lab in rgs_partitions(N): rec.append(metrics(n,lab))
    print('n',n,'partitions',len(rec))
    for k in range(1,N+1):
        exact=[x for x in rec if x[0]<=k]
        thresholds=sorted(set([x[3] for x in exact]))
        pareto=[]; best=None
        for eps in thresholds:
            b=min(x[1] for x in exact if x[3]<=eps)
            if best is None or b<best:
                pareto.append((eps,b)); best=b
        print('k',k,'pareto_inf',[(str(a),str(b)) for a,b in pareto])
    print()
