"""Python 3.10+. Integer verification. Run from the certificate directory."""
from certificate import logbounds,ln2
from pathlib import Path
import sys
def ints(name):
    return list(map(int,Path(name).read_text().split()))
def entropy_grid():
    H=2**15
    grid=ints("heights.txt")
    assert grid==grid[::-1]
    assert len(grid)==H+1 and grid[0]==grid[H]==0
    def loss(k):
        j=0
        while 2*k<=H:
            k*=2
            j+=1
        # Units of 1/ln2[1]. Both logbounds endpoints share a scale.
        return j*ln2[1]+logbounds(H,k)[0]
    for i in range(1,H):
        assert 0<=grid[i]*H*ln2[1] <= (i*loss(i)+(H-i)*loss(H-i))*2**40
    print("All 32769 chord heights verified.")
def main(file):
    assert __debug__, "Do not enable Python -O"
    entropy_grid()
    n,*raw=ints('high16_21.chain')
    assert n==4872 and len(raw)==3*n
    rows=list(zip(*[iter(raw)]*3))
    G=1<<14
    M=1<<62
    # Reconstruct the 15-bit labels and check the deterministic shift rule.
    labels={0:0}
    todo=[0]
    while todo:
        i=todo.pop()
        a,b,p=rows[i]
        assert 0<=p<=G
        for bit,(dest,weight) in enumerate([(a,G-p),(b,p)]):
            assert 0<=dest<n
            if not weight: continue
            lab=(2*labels[i]+bit)%32768
            if dest not in labels:
                labels[dest]=lab
                todo.append(dest)
            assert labels[dest]==lab
    assert len(set(labels.values()))==n
    h=ints(file)
    assert len(h)==n and min(h)>=0 and max(h)<=M
    # Fixed-count relative value iteration with floors. Only the final minimum matters.
    v=[0]*n
    def numer(i,a,b,p):
        return G*h[i]-M*p+(G-p)*v[a]+p*v[b]
    for _ in range(400):
        u=[numer(i,*row)//G for i,row in enumerate(rows)]
        v=[x-u[0] for x in u]
    w=[numer(i,*row)-G*v[i] for i,row in enumerate(rows)]
    print("states",n,"minimum",min(w),"denominator",G*M,"spread",max(w)-min(w))
    print("lower trillionths",min(w)*10**12//(G*M))
    assert min(w)*10**12>544415735477*G*M
if __name__=='__main__':main(sys.argv[1] if len(sys.argv)>1 else 'exact24.txt')
