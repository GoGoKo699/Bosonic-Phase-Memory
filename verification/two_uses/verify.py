"""Run with OPENBLAS_NUM_THREADS=1 python verify.py. Python 3.10+ and NumPy."""
import itertools
import numpy as np
from direct import check, build
from shifts import calc, gf8_product

rng = np.random.default_rng(23072026)
norm = np.linalg.norm

def close(a,b):
    np.testing.assert_allclose(a,b,atol=1e-9,rtol=0)

def leq(a,b):
    if not a <= b+1e-9:
        raise AssertionError((a,b))

def audit(W,V,n):
    """Start from one arbitrary normalized Kraus operator and a common isometry."""
    d = W.shape[1]
    m = V.shape[0]//d
    eye = np.eye(d)
    close(V.conj().T@V,np.eye(n*n))
    close(norm(W)**2,d)
    J = lambda u: np.kron(eye,u[:,None])
    def errors(index):
        A = np.array([V[:,index==i]@W[index==i] for i in range(n)])
        a = np.trace(A.reshape(n,d,m,d),axis1=1,axis2=3)/d
        X = A-np.array([J(v) for v in a])
        p = norm(A,axis=(1,2))**2/d
        close(p.sum(),1.)
        close(norm(X)**2,d*(1-norm(a)**2))
        return A,a,X,p

    rows,cols = np.indices((n,n)).reshape(2,-1)
    A,a,X,p = errors(rows)
    B,b,Y,q = errors(cols)
    x,y = norm(X),norm(Y)
    e = x*x+y*y
    leq(norm(a[p>0].T/np.sqrt(p[p>0]),2),1.)
    beta = np.zeros_like(b)
    beta[q>0] = b[q>0]/np.sqrt(q[q>0,None])
    leq(norm(np.abs(a.conj()@beta.T).sum(axis=0)),1+np.sqrt(n/d)*x)
    Z = np.array([J(u).conj().T@v for u,v in zip(beta,Y)])
    z = norm(Z)
    L = Y-np.array([J(u)@v for u,v in zip(beta,Z)])
    leq(norm(L)**2,y*y-z*z)
    close(np.trace(Z,axis1=1,axis2=2),0.)
    S = unfiltered = excess = cost = 0.
    for j in range(n):
        if q[j]==0:
            continue
        H = B[j].conj().T@B[j]
        vals,vec = np.linalg.eigh(H)
        G = (vec*np.sqrt(q[j]/np.maximum(vals,q[j])))@vec.conj().T
        leq(d/2,np.trace(G).real)
        excess += np.maximum(vals-q[j],0.).sum()
        for i in range(n):
            C = A[i].conj().T@B[j]
            row = W[i*n+j]
            close(C,np.outer(row.conj(),row))
            t = np.trace(C).real
            if t<=1e-15:
                continue
            D = C/t
            U = (D-eye*np.trace(D@G)/np.trace(G))@G
            close(np.trace(U),0.)
            leq(norm(U),1.)
            loss = norm(B[j]@U.conj().T)**2
            leq(loss,q[j])
            cost += loss
            unfiltered += norm(B[j]@(D-eye/d))**2
            S += np.vdot(U,C)
    close(S.imag,0.)
    leq(excess,np.sqrt(d)*z+y*y)
    leq(cost,n)
    leq(d-1-y*y-np.sqrt(d)*z,S.real)
    leq(S.real,np.sqrt(n)*(x+np.sqrt(max(0.,y*y-z*z)))+(1+np.sqrt(n/d)*x)*z)
    leq(d,1+e+np.sqrt(e*(2*n+(np.sqrt(d)+1+np.sqrt(n*e/d))**2)))
    return e,cost,unfiltered

def rand(r,c):
    return rng.standard_normal((r,c))+1j*rng.standard_normal((r,c))

def arbitrary_channels():
    trials = 0
    for n,d in [(2,2),(3,4),(4,2),(5,4),(7,3)]:
        m = (n*n+d-1)//d
        for trial in range(8):
            T = rand(3*n*n,d)*np.exp(rng.uniform(-1.5,1.5,(3*n*n,1)))
            if trial==0:
                T.reshape(3,n,n,d)[:,0,:,:] = 0
            enc = np.linalg.qr(T)[0].reshape(3,n*n,d)
            V = np.linalg.qr(rand(m*d,n*n))[0]
            close(sum(K.conj().T@K for K in enc),np.eye(d))
            mean = 0.
            for K in enc:
                w = norm(K)**2/d
                mean += w*audit(K/np.sqrt(w),V,n)[0]
                trials += 1
            scores = []
            for idx in np.indices((n,n)).reshape(2,-1):
                score = 0.
                for K in enc:
                    for i in range(n):
                        M = (V[:,idx==i]@K[idx==i]).reshape(d,m,d)
                        score += norm(np.trace(M,axis1=0,axis2=2))**2/d**2
                scores.append(score)
            close(mean,d*(2-sum(scores)))
    print("Mixed channels: verified",trials,"normalized complex Kraus terms.")
    for d in (3,5,9):
        W = np.tile(np.eye(d),(d,1))/np.sqrt(d)
        _,cost,bad = audit(W,np.eye(d*d),d)
        close(bad,(d-1)**2)
        assert bad>d
        print(f"Filter control d=N={d}: filtered {cost:.8f} <= {d}, unfiltered {bad:.8f} > {d}.")

def moments():
    for t in (2,3,4):
        d = 2*t
        h,ell = np.indices((t,t))
        # Only the relative shifts of the final group at t=4 matter.
        data = []
        for shifts in itertools.product(range(d),repeat=t if t==4 else 0):
            f = (h%3)*ell
            if shifts:
                f[-1] += shifts
            data.append(calc(d,f%d)[2])
        b0 = 2*t-2*int(t%3!=0)
        ref = (2*t-1)**2/t**2-b0*(t-1)/t**3
        close(np.mean(data),ref)
        print(f"Triple groups t={t}: E S2={ref:.9f} from {len(data)} reduced tables.")
    for d,t in [(2,2),(3,2),(4,2),(5,2),(2,3)]:
        data = [calc(d,np.array(f).reshape(t,t))[2] for f in itertools.product(range(d),repeat=t*t)]
        ref = (d-1)*(2*t-1)/t**2
        close(np.mean(data),ref)
        print(f"Independent shifts d={d} t={t}: E S2={ref:.9f}.")

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    print("NumPy",np.__version__)
    close(check(8,2),(19+1/np.tan(np.pi/16))/32)
    close(check(8,2,'rows'),23/32)
    for t in (2,3,4,6,12):
        d = 2*t
        i,j = np.indices((t,t))
        for name,f in [("carry",(i+j)//t),("product",(i*j)%d)]:
            score = calc(d,f,direct=t<=4)[1]
            print(f"{name:7s} N={t*d:3d} logical d={d:2d} F={score:.12f}")
            if t<=4:
                a,b = np.indices((t*d,t*d))
                colors = (a//t+b//t+f[a%t,b%t])%d
                W,V = build(t*d,t,colors=colors)
                e,_,_ = audit(W,V.reshape(-1,(t*d)**2),t*d)
                close(e,1-4*d*(score-.75))
    shifts = np.array([[gf8_product(a,b) for a in range(4)] for b in range(4)])
    print("GF(8) alternative",calc(8,shifts,field=True,direct=True)[1])
    arbitrary_channels()
    moments()
    print("All comparisons passed at absolute tolerance 1e-9.")
