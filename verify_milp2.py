#!/usr/bin/env python3
"""Second-implementation optimality check for MILP rows: different encoding
(maximise covered residues, class mod M included as a variable, only
translation symmetry r_{d0}=0 -- no unit-scaling symmetry), HiGHS via
scipy. Compares optimum with u_values.csv."""
import csv, os, sys, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
HERE=os.path.dirname(os.path.abspath(__file__))
def solve2(M, tl=600):
    ds=[d for d in range(2,M+1) if M%d==0]
    idx={};n=0
    for d in ds:
        for r in ([0] if d==ds[0] else range(d)): idx[(d,r)]=n;n+=1
    y0=n;n+=M
    c=np.zeros(n);c[y0:]=-1  # maximise covered
    A=lil_matrix((len(ds)+M,n));lo=[];hi=[]
    for i,d in enumerate(ds):
        for r in ([0] if d==ds[0] else range(d)): A[i,idx[(d,r)]]=1
        lo.append(1);hi.append(1)
    for x in range(M):
        i=len(ds)+x;A[i,y0+x]=-1
        for d in ds:
            if (d,x%d) in idx: A[i,idx[(d,x%d)]]+=1
        lo.append(0);hi.append(np.inf)
    res=milp(c,integrality=np.ones(n),bounds=Bounds(0,1),
             constraints=LinearConstraint(A.tocsr(),lo,hi),
             options={'time_limit':tl,'mip_rel_gap':0})
    assert res.status==0,(M,res.status)
    return M-round(-res.fun)
rows=list(csv.DictReader(open(os.path.join(HERE,'u_values.csv'))))
sel=[r for r in rows if r['method'].startswith('MILP')]
if len(sys.argv)>1: sel=[r for r in sel if int(r['M']) in map(int,sys.argv[1:])]
for r in sel:
    M=int(r['M']);t=time.time();u2=solve2(M)
    print(M,'csv',r['u'],'milp2',u2,round(time.time()-t,1),'s',flush=True)
    assert u2==int(r['u'])
print('OK second encoding agrees on',len(sel),'MILP rows')
