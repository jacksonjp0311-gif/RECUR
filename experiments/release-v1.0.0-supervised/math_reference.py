"""Bounded exact arithmetic reference routines; no model or external actions."""
from fractions import Fraction as F
from math import comb

def rational(x):
    if type(x) not in (int,str) or len(str(x))>40: raise ValueError('bounded rational required')
    return F(x)
def poly(c):
    if not isinstance(c,list) or not 1<=len(c)<=17: raise ValueError('degree 0..16')
    return [rational(v) for v in c]
def canonical(c):
    c=list(c)
    while len(c)>1 and c[-1]==0:c.pop()
    return c
def multiply(a,b):
    a,b=poly(a),poly(b); c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return canonical(c)
def identity(a,b,c):return multiply(a,b)==canonical(poly(c))
def difference(a):
    a=poly(a);return [sum(a[k]*comb(k,j)*(-1)**(k-j+1) for k in range(j+1,len(a))) for j in range(len(a)-1)] or [F(0)]
def matrix(a):
    if not isinstance(a,list) or not 1<=len(a)<=8 or any(not isinstance(r,list) for r in a):raise ValueError('bounded matrix')
    n=len(a[0]);
    if not 1<=n<=8 or any(len(r)!=n for r in a):raise ValueError('rectangular matrix required')
    return [[rational(x) for x in r] for r in a]
def rank_det(a):
    a=matrix(a);m,n=len(a),len(a[0]);rank=0;det=F(1)
    for j in range(n):
        pivot=next((i for i in range(rank,m) if a[i][j]),None)
        if pivot is None:continue
        if pivot!=rank:a[rank],a[pivot]=a[pivot],a[rank];det=-det
        p=a[rank][j];det*=p
        for i in range(rank+1,m):
            f=a[i][j]/p;a[i]=[x-f*y for x,y in zip(a[i],a[rank])]
        rank+=1
        if rank==m:break
    return rank,(det if rank==m else F(0)) if m==n else None
def interval_product(a,b):
    a,b=[rational(x) for x in a],[rational(x) for x in b]
    if len(a)!=2 or len(b)!=2 or a[0]>a[1] or b[0]>b[1]:raise ValueError('ordered endpoints')
    q=[x*y for x in a for y in b];return min(q),max(q)
def describe(xs):
    if not isinstance(xs,list) or not 1<=len(xs)<=1000:raise ValueError('bounded data')
    a=[rational(x) for x in xs];mu=sum(a)/len(a)
    return {'count':len(a),'mean':mu,'population_variance':sum((x-mu)**2 for x in a)/len(a),'min':min(a),'max':max(a)}
