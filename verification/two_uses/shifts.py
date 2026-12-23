import itertools
import numpy as np
from direct import check

def calc(d,shifts,field=False,direct=False):
    t=len(shifts)
    n=d*t
    if field:
        character=np.array([[(-1)**(int(p & x).bit_count()) for x in range(d)] for p in range(1,d)])
    else:
        character=np.exp(2j*np.pi*np.outer(np.arange(1,d),np.arange(d))/d)
    H=character[:,shifts]/t
    lam=np.linalg.svd(H,compute_uv=False)**2
    assert np.max(lam) < 1+1e-10 and abs(np.sum(lam)-(d-1)) < 1e-9
    L=np.sum(1-np.sqrt(np.where(lam>=1-1e-12,0,1-lam)))
    F=0.75+(t-L)/(4*n)
    if direct:
        i,j=np.indices((n,n))
        a,b,c=i//t,j//t,shifts[i%t,j%t]
        colors=(a^b^c) if field else (a+b+c)%d
        vals=check(n,t,colors=colors)
        predicted=np.array([1,1-L/(2*n),1-L/(2*n),1/d])
        assert np.max(abs(vals-predicted))<1e-9 and abs(vals.mean()-F)<1e-9
    return np.array([L,F, np.sum(lam**2), np.sum(lam**3),np.max(lam)])

def exact(d,t):
    c=np.mean([calc(d,np.reshape(a,(t,t))) for a in itertools.product(range(d),repeat=t*t)],axis=0)
    assert abs(c[2]-(d-1)*(2*t-1)/t**2)<1e-9
    assert abs(c[3]-(d-1)*(5*t*t-6*t+2)/t**4)<1e-9
    print(f'Exact average d={d} t={t}: L,F,EΣλ²,EΣλ³,Eλmax',c)

def gf8_product(a,b):
    out=0
    while b:
        if b&1: out^=a
        b>>=1; a<<=1
        if a & 8: a^=11 # X³+X+1
    return out

if __name__=='__main__':
    np.set_printoptions(precision=10)
    for d,t in [(2,2),(2,3),(3,2),(4,2),(5,2)]: exact(d,t)
    rng=np.random.default_rng(20261223)
    for d,t in [(3,3),(4,4),(5,4),(6,5),(7,4),(8,4)]:
        shifts=rng.integers(d,size=(t,t))
        print('Shifts',d,t,shifts.tolist())
        print('L,F,Σλ²,Σλ³,λmax',calc(d,shifts,direct=True))
    shifts=np.array([[gf8_product(a,b) for a in range(4)] for b in range(4)])
    print('GF8',shifts.tolist())
    c=calc(8,shifts,field=True,direct=True)
    print('L,F,Σλ²,Σλ³,λmax',c)
    assert abs(c[2]-2.5)<1e-9 and c[4]<.5+1e-9 and c[0]<4 and c[1]>.75
    for d in [8,9,12,20,25,32,64,80,100]:
        t=(d+4)//2
        c=calc(d,rng.integers(d,size=(t,t)))
        print(f'd={d}, t={t}, L,F,Σλ²,Σλ³,λmax',c)
