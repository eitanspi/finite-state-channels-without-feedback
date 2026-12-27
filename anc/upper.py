"""Verify the dual bound using integer transfer matrices instead of submask enumeration."""
from certificate import D, loss
import sys
from array import array
def upper(file):
    assert __debug__, "Do not use Python -O"
    with open(file) as f:
        m=int(f.readline())
        vals=list(map(int,f.read().split()))
    n=1<<m
    assert len(vals)==3*n//2
    q,v=vals[:n//2],vals[n//2:]
    L=[loss(p) for a in q for p in (D-a,a)]
    L+=L[::-1]
    v+=v[::-1]
    # Replace output coordinates by input bits from left to right.
    # Top half only: fix the oldest input bit to zero.
    b=L[:]
    for k in range(m,-1,-1):
        stride=1<<k
        for start in range(0,len(b),2*stride):
            old=(start>>(k+1))&1
            for i in range(start,start+stride):
                x,y=b[i],b[i+stride]
                if old==0:b[i],b[i+stride]=2*x,x+y
                else:b[i],b[i+stride]=x+y,2*y
    den=2*n
    def val(i):
        return (b[i]+den-1)//den-D*((i^(i>>1))&1)+v[i]-v[i>>1]
    best,arg=max((val(i),-i) for i in range(2*n))
    print('order',m,'edges',4*n,'first max',-arg,'upper trillionths',best,'span trillionths',max(v)-min(v))
    return best
if __name__=='__main__':upper(sys.argv[1])
