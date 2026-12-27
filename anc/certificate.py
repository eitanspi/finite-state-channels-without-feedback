"""Independent no-feedback converse checker. Standard library and integers only.
Usage: python3 certificate.py testNN.txt. Each row carries either a one-probability
or a potential, in units 1/D. Bits in words are oldest first."""
from fractions import Fraction as F
import sys

D=10**12
T=20
def logbounds(a,b):
    # ln(a/b), 1<=a/b<=2. Fixed-point enclosures via atanh.
    assert b<=a<=2*b
    N=10**23
    u,v=a-b,a+b
    x,y=u,v
    lo=0
    for j in range(T):
        lo+=2*N*x//((2*j+1)*y)
        x*=u*u
        y*=v*v
    hi=lo+T+1+2*N*x*v*v//((2*T+1)*y*(v*v-u*u))
    return lo,hi
ln2=logbounds(2,1)
def loss(a):
    assert 0<a<D
    j=0
    while a*2<=D:a*=2;j+=1
    return j*D+1+D*logbounds(D,a)[1]//ln2[0]

def check(file):
    with open(file) as f:
        m=int(f.readline())
        data=list(map(int,f.read().split()))
    n=1<<m
    q,v=data[:n//2],data[n//2:]
    assert len(v)==n
    L=[loss(p) for a in q for p in (D-a,a)]
    L+=L[::-1]
    v+=v[::-1]
    # Use complement invariance only. For each x, bits y corresponding to
    # transitions can be arbitrary. Enumerate all submasks of the change set.
    best=-10**60
    for x in range(2*n):
        trans=x^(x>>1)
        fixed=x&(x>>1)
        count=1<<trans.bit_count()
        sub=trans
        total=0
        while True:
            total+=L[fixed|sub]
            if sub==0:break
            sub=(sub-1)&trans
        val=(total+count-1)//count-D*(trans&1)+v[x]-v[x>>1]
        if val>best:best=val;arg=x
    print(file,'order',m,'all edges',4*n,'max at',format(arg,'0%db'%(m+2)),
          'upper',best,'/',D,'potential span',max(v)-min(v),'/',D)
    return F(best,D)
if __name__=='__main__':
    for f in sys.argv[1:]:check(f)
