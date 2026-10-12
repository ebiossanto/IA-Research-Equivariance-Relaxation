"""CP-SAT research template. Requires: pip install ortools.

The exact joint model uses one-hot encoder variables z[x,q], decoder bits c[q,b],
and transition choices u[i,q,s]. Products are linearized by auxiliary Booleans.
CP-SAT is integer-only, which fits mismatch counts and Hamming costs exactly.
"""
try:
    from ortools.sat.python import cp_model
except ImportError as e:
    raise SystemExit('Install OR-Tools: pip install ortools') from e

def build_model(n,k,max_transition_mismatches):
    N=1<<n; M=cp_model.CpModel()
    z={(x,q):M.new_bool_var(f'z_{x}_{q}') for x in range(N) for q in range(k)}
    for x in range(N): M.add_exactly_one(z[x,q] for q in range(k))
    # symmetry breaking: state 0 uses label 0; used labels form a prefix
    M.add(z[0,0]==1)
    used={q:M.new_bool_var(f'used_{q}') for q in range(k)}
    for q in range(k):
        for x in range(N): M.add(z[x,q] <= used[q])
        M.add(sum(z[x,q] for x in range(N)) >= used[q])
        if q: M.add(used[q] <= used[q-1])
    # deterministic compressed updates
    u={(i,q,s):M.new_bool_var(f'u_{i}_{q}_{s}') for i in range(n) for q in range(k) for s in range(k)}
    for i in range(n):
      for q in range(k): M.add_exactly_one(u[i,q,s] for s in range(k))
    # mismatch indicator: match iff source label q, update q->s, toggled state label s
    mismatch={}
    for i in range(n):
      terms=[]
      for x in range(N):
        match_terms=[]
        for q in range(k):
          for s in range(k):
            w=M.new_bool_var(f'w_{i}_{x}_{q}_{s}')
            M.add(w<=z[x,q]); M.add(w<=u[i,q,s]); M.add(w<=z[x^(1<<i),s])
            M.add(w>=z[x,q]+u[i,q,s]+z[x^(1<<i),s]-2)
            match_terms.append(w)
        mis=M.new_bool_var(f'mis_{i}_{x}')
        M.add(sum(match_terms)+mis==1); mismatch[i,x]=mis; terms.append(mis)
      M.add(sum(terms)<=max_transition_mismatches)
    return M,z,u,mismatch
