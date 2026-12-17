"""Exact fault-count witnesses for source routing with noisy native reports.

A report of zero forces the report-flip mask to equal the true syndrome.
The integer DP therefore counts every source and slot history once, while
recording the Hamming weight of the necessary report mask.  The Pareto
fronts establish the finite five-column check; the proof in science/ gives
the analytic bounds for general rates and the scalable source family.
"""
from itertools import combinations_with_replacement
from collections import defaultdict
from functools import reduce
from operator import xor

# DP exact counts for 15 independent slot fault bits at each weight/parity/syndrome
local=defaultdict(int,{(0,0):1})
for slot in range(1,16):
    new=local.copy()
    for (weight,s),n in local.items():new[weight+1,s^slot]+=n
    local=new
assert sum(local.values())==2**15

def hist(columns):
    burst=defaultdict(int,{(0,0):1})
    for col in columns:
        new=burst.copy()
        for (weight,s),n in burst.items():new[weight+1,s^col]+=n
        burst=new
    assert sum(burst.values())==2**5
    accepted=defaultdict(int)
    for (b,s),nb in burst.items():
        for (l,t),nl in local.items():
            accepted[b,l,(s^t).bit_count()]+=nb*nl
    assert sum(accepted.values())==2**20
    return accepted

def pareto(triples):
    return sorted(x for x in triples if not any(y!=x and all(a<=b for a,b in zip(y,x)) for y in triples))

def odd_frontier(columns):
    d=hist(columns)
    return pareto([t for t,n in d.items() if n and (t[0]+t[1])%2])

layout=[[1,2,4],[3,5,13],[6,7,12],[8,9,15],[10,11,14]]
assert sorted(sum(layout,[]))==list(range(1,16))
columns=tuple(reduce(xor,t) for t in layout)
assert columns==(7,11,13,14,15)
# Candidate exact Pareto front. Each entry means p^b*q^l*r^h.
expected=sorted([(5,0,0),(1,0,3),(3,0,1),(0,1,1),(0,3,0),(1,2,0),(2,1,0)])
actual=odd_frontier(columns)
print('layout',layout,'columns',columns,'optimal Pareto',actual)
assert actual==expected

# Check every possible multiset of five XOR columns with total XOR zero.
# This relaxes realizability to a superset, so validates all physical assignments.
n=0;all_terms=[]
for cols in combinations_with_replacement(range(16),5):
    if reduce(xor,cols):continue
    n+=1
    f=odd_frontier(cols)
    # Every term in target can be matched or beaten (smaller coordwise cost).
    for t in expected:
        assert any(all(x<=y for x,y in zip(v,t)) for v in f),(cols,t,f)
    all_terms.append((cols,f))
print('verified universal dominance across',n,'syndrome column multisets; each DP counted all 2^20 faults')

# Validate finite accepted infidelity and compare example native assignment at q=p^5,
# report r=p^2: exact exponent 5 versus at most 3.
def finite(cols,p,q,r):
    d=hist(cols)
    A=J=0.
    for (b,l,h),count in d.items():
        prob=count*p**b*(1-p)**(5-b)*q**l*(1-q)**(15-l)*r**h*(1-r)**(4-h)
        A+=prob
        if (b+l)%2:J+=prob
    return A,J/A
for p in (1e-2,1e-3,1e-4):
    q=p**5;r=p**2
    a,e=finite(columns,p,q,r)
    a0,e0=finite((7,1,4,10,8),p,q,r)
    print('p',p,'target acceptance and error',a,e,'previous assignment',a0,e0,'normalized',e/p**5,e0/p**3)

# Verify the current scaling.md equal-size k=7 orbit representative fixture.
# Take native m=6 check labels by deleting bit 6 from even-parity k-bit words.
k=7;m=k-1;K=(1<<k)-1;native=(1<<m)-1
reps=[3,5,9,15,23,27,58,53,125]
def shift(a,j): return ((a<<j)|(a>>(k-j))) & K
bundles=[tuple(shift(a,j)&native for a in reps) for j in range(k)]
assert sorted(sum(map(list,bundles),[]))==list(range(1,1<<m))
cols=tuple(reduce(xor,t) for t in bundles)
assert cols==tuple(native^(1<<i) for i in range(m))+(native,)
# Min local parity costs at each true local syndrome; construct via 1 or 2 slots,
# or use the 1,2,3 collinear triple for odd parity, zero syndrome.
terms=[]
for bmask in range(1<<k):
    b=bmask.bit_count()
    bs=reduce(xor,(c for i,c in enumerate(cols) if (bmask>>i)&1),0)
    for t in range(1<<m):
        # Total input fault parity must be odd. Minimal odd local weight is 1 for
        # nonzero t, 3 for zero; minimal even is 2 for nonzero t, 0 for zero.
        l=(1 if t else 3) if b%2==0 else (2 if t else 0)
        terms.append((b,l,(bs^t).bit_count()))
f=pareto(list(set(terms)))
# For k>5, intermediate odd weights are nondominated componentwise but never
# beat the endpoints for positive exponents because (b,h) lie on a line.
assert f==sorted([(0,1,1),(0,3,0),(1,0,k-2),(1,2,0),(2,1,0)]+[(j,0,k-1-j) for j in range(3,k-1,2)]+[(k,0,0)])
print('equal-size k=7 orbit GL/native fixture checked, bundle sizes',set(map(len,bundles)),'columns',cols,'Pareto',f)
