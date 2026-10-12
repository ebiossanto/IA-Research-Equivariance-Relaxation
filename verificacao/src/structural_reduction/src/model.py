from collections import Counter, defaultdict
from dataclasses import dataclass, asdict
from fractions import Fraction
import random, json

def fibers(labels):
    d=defaultdict(list)
    for x,q in enumerate(labels): d[q].append(x)
    return d

def canonical(labels):
    mp={}; out=[]
    for q in labels:
        if q not in mp: mp[q]=len(mp)
        out.append(mp[q])
    return tuple(out)

def optimal_error(n, labels):
    N=1<<n; total=0
    for F in fibers(labels).values():
        for i in range(n):
            o=sum((x>>i)&1 for x in F); total+=min(o,len(F)-o)
    return Fraction(total,n*N)

def best_updates(n, labels):
    fs=fibers(labels); updates=[]; defects=[]
    N=1<<n
    for i in range(n):
        T={}; ok=0
        for q,F in fs.items():
            c=Counter(labels[x^(1<<i)] for x in F)
            dest,count=min(c.items(), key=lambda z:(-z[1],z[0]))
            T[q]=dest; ok+=count
        updates.append(T); defects.append(Fraction(N-ok,N))
    return updates,tuple(defects)

def relation_defects(n, labels):
    """Weighted defects for transition, involution and commutation relations."""
    T, trans=best_updates(n,labels); N=1<<n
    inv=[]
    for i in range(n):
        bad=sum(T[i].get(T[i].get(labels[x],-1),-2)!=labels[x] for x in range(N))
        inv.append(Fraction(bad,N))
    comm={}
    for i in range(n):
        for j in range(i+1,n):
            bad=0
            for x in range(N):
                q=labels[x]
                a=T[i].get(T[j].get(q,-1),-2)
                b=T[j].get(T[i].get(q,-1),-3)
                bad += a!=b
            comm[f'{i},{j}']=Fraction(bad,N)
    return T,trans,tuple(inv),comm

def pair_distance(a,b):
    N=len(a); bad=0; tot=N*(N-1)//2
    for x in range(N):
      for y in range(x+1,N): bad += ((a[x]==a[y]) != (b[x]==b[y]))
    return Fraction(bad,tot) if tot else Fraction(0)

def partial_refinements(n,k):
    """Coordinate quotients plus one-coordinate partial refinements, all coordinate choices."""
    out=set(); coords=range(n)
    from itertools import combinations
    for r in range(n+1):
      for keep in combinations(coords,r):
        hidden=[i for i in coords if i not in keep]
        base=[]
        for x in range(1<<n):
            q=sum(((x>>i)&1)<<j for j,i in enumerate(keep)); base.append(q)
        base=tuple(base)
        if len(set(base))<=k: out.add(canonical(base))
        if not hidden: continue
        for reveal in hidden:
          groups=range(1<<r)
          # enumerate A only when manageable and budget allows
          max_t=min(k-(1<<r),1<<r)
          if max_t<0: continue
          from itertools import combinations
          for t in range(max_t+1):
            for A in combinations(groups,t):
              A=set(A); labels=[]
              for x,q in enumerate(base):
                labels.append((q, ((x>>reveal)&1) if q in A else -1))
              out.add(canonical(labels))
    return list(out)

def glued_quotient(n, region_coord, keep_left, keep_right):
    """Use different coordinate quotients on the two half-cubes."""
    labels=[]
    for x in range(1<<n):
      side=(x>>region_coord)&1; keep=keep_right if side else keep_left
      q=tuple((x>>i)&1 for i in keep)
      labels.append((side,q))
    return canonical(labels)

@dataclass
class Candidate:
    labels: tuple
    error: Fraction
    trans_max: Fraction
    inv_max: Fraction
    comm_max: Fraction
    distance_partial: Fraction
    classes: int
    def to_json(self):
      d=asdict(self); d['labels']=list(self.labels)
      for k,v in list(d.items()):
        if isinstance(v,Fraction): d[k]=f'{v.numerator}/{v.denominator}'
      return d

def evaluate(n,labels,partials):
    labels=canonical(labels); _,tr,inv,comm=relation_defects(n,labels)
    dist=min((pair_distance(labels,p) for p in partials),default=Fraction(1))
    return Candidate(labels,optimal_error(n,labels),max(tr),max(inv),max(comm.values(),default=Fraction(0)),dist,len(set(labels)))

def stochastic_search(n,k,steps=25000,seed=1,min_distance=Fraction(0)):
    rnd=random.Random(seed); partials=linear_partial_refinements(n,k)
    current=canonical(tuple(rnd.randrange(k) for _ in range(1<<n)))
    best=None
    def score(c):
      penalty=max(Fraction(0),min_distance-c.distance_partial)
      return float(c.error + 2*c.trans_max + c.inv_max + c.comm_max + 10*penalty)
    cur=evaluate(n,current,partials); s=score(cur)
    for step in range(steps):
      cand=list(cur.labels); cand[rnd.randrange(1<<n)]=rnd.randrange(k); cand=canonical(cand)
      if len(set(cand))>k: continue
      ce=evaluate(n,cand,partials); ns=score(ce)
      temp=max(.001,1-step/steps)*.03
      if ns<s or rnd.random()<pow(2.718281828,-(ns-s)/temp): cur,s=ce,ns
      if ce.distance_partial>=min_distance and (best is None or (ce.trans_max,ce.error)<(best.trans_max,best.error)): best=ce
    return best,partials

def span(vectors):
    S={0}
    for v in vectors: S |= {x^v for x in list(S)}
    return frozenset(S)

def all_subspaces(n):
    subs={frozenset({0})}; changed=True
    while changed:
      changed=False
      for S in list(subs):
        for v in range(1,1<<n):
          if v not in S:
            T=span(tuple(S)+(v,))
            if T not in subs: subs.add(T); changed=True
    return sorted(subs,key=lambda s:(len(s),tuple(s)))

def quotient_labels(n,V):
    reps={}; labels=[]
    for x in range(1<<n):
      cos=frozenset(x^v for v in V)
      if cos not in reps: reps[cos]=len(reps)
      labels.append(reps[cos])
    return canonical(labels)

def linear_partial_refinements(n,k):
    """All linear quotients and one-linear-functional partial refinements on Q_n."""
    out=set()
    for V in all_subspaces(n):
      base=quotient_labels(n,V); m=len(set(base))
      if m<=k: out.add(base)
      if m>=k or len(V)==1: continue
      fs=fibers(base)
      groups=sorted(fs)
      max_t=min(k-m,m)
      # any linear functional not constant on V can split every coset evenly
      functionals=[a for a in range(1,1<<n) if any(((a&v).bit_count()&1) for v in V)]
      from itertools import combinations
      for a in functionals:
        for t in range(max_t+1):
          for A in combinations(groups,t):
            A=set(A); lab=[]
            for x,q in enumerate(base):
              bit=((a&x).bit_count()&1) if q in A else -1
              lab.append((q,bit))
            out.add(canonical(lab))
    return list(out)
