"""Direct Kraus calculation for two computational dephasing channels.
Real encoding and decoding. All fidelities here are squared / overlap.
"""
import numpy as np


def gram_root(G):
    vals, vecs = np.linalg.eigh(G)
    assert vals.min() > -1e-10
    return (vecs * np.sqrt(np.where(vals>1e-11, vals, 0))) @ vecs.T

def build(n,t,mode='balanced', blocks=None, colors=None):
    d=n//t
    assert d*t==n and t>=2
    if blocks is None: blocks=np.arange(n).reshape(d,t)
    assert np.array_equal(np.sort(np.ravel(blocks)), np.arange(n))
    i,j=np.indices((n,n)).reshape(2,-1)
    E=np.zeros((n*n,d))
    l=max(2*n,n*t)
    W=np.zeros((d,l,n*n))
    for k in range(d):
        ix=np.flatnonzero(np.isin((i+j)%n,blocks[k]) if colors is None else colors.reshape(-1)==k)
        E[ix,k]=1/np.sqrt(n*t)
        B=np.hstack((np.eye(n)[i[ix]],np.eye(n)[j[ix]]))/np.sqrt(t)
        G=B.T@B
        if mode=='balanced': T=gram_root(G)
        elif mode=='rows':
            C=G[:n,n:]
            T=np.block([[np.eye(n),C],[np.zeros((n,n)),gram_root(np.eye(n)-C.T@C)]])
        else: raise ValueError(mode)
        T=np.pad(T,((0,l-2*n),(0,0)))
        # Orthogonal Procrustes on the full set of row and column vectors
        a,s,bh=np.linalg.svd(T@B.T,full_matrices=False)
        Q=a@bh
        assert np.max(abs(Q@B-T)) < 1e-9
        W[k][:,ix]=Q
    flat=W.reshape(d*l,n*n)
    assert np.max(abs(E.T@E-np.eye(d)))<1e-9
    assert np.max(abs(flat.T@flat-np.eye(n*n)))<1e-9
    return E,W

def check(n,t,mode='balanced',blocks=None,colors=None):
    d=n//t
    E,W=build(n,t,mode,blocks,colors)
    i,j=np.indices((n,n)).reshape(2,-1)
    fidelities=[]
    for labels in [np.zeros(n*n),i,j,np.arange(n*n)]:
        f=0.
        tp=np.zeros((d,d))
        for value in np.unique(labels):
            # K_s = (I ⊗ <s|) W P_value E. Implement the projector by indexing.
            ix=np.flatnonzero(labels==value)
            K=(W[:,:,ix]@E[ix]).transpose(1,0,2)
            f += np.sum(abs(np.trace(K,axis1=1,axis2=2))**2)/d**2
            tp += np.einsum('sij,sik->jk',K.conj(),K)
        assert np.max(abs(tp-np.eye(d))) < 1e-9
        fidelities.append(f)
    f=np.mean(fidelities)
    print(f'N={n:3d} slots={t:2d} logical={d:2d} {mode:8s} none,row,col,both =', np.round(fidelities,10), f'F={f:.12f}')
    if colors is not None:
        return np.array(fidelities)
    if blocks is None:
        if mode=='balanced':
            q=np.arange(n)
            a=np.abs(np.fft.fft(np.arange(n)<t))/t
            S=0.5+(1+np.sqrt(np.maximum(0,1-a*a)).sum())/(2*n)
            expected=[1,S,S,1/d]
        else:
            expected=[1,1,1-1/t+1/n,1/d]
        assert np.max(abs(np.array(fidelities)-expected))<1e-9
    return f

if __name__=='__main__':
    np.set_printoptions(precision=10)
    f=check(8,2)
    assert abs(f-(19+1/np.tan(np.pi/16))/32)<1e-9 and f>0.75
    assert check(8,2,'rows') < 0.75
    for t in [2,3,4,6,8]:
        for d in [2,3,4,5,6,8,10,12]:
            n=t*d
            if n<=32: check(n,t)
