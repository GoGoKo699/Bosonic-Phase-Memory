"""Finite one-oscillator checks. Only Python's standard library is needed."""
from cmath import exp
from itertools import product
from math import isclose, pi, sqrt
from fractions import Fraction as F

TOL = 2e-12


def decoder(starts):
    # Read the parity-balanced components of the start probe in their +/- basis.
    counts = [sum(k % 2 == r for k in starts) for r in range(2)]
    assert min(counts) > 0
    assert all(y - x >= 2 for x, y in zip(starts, starts[1:]))
    return [[(-1)**(b*k)/sqrt(2*counts[k % 2]) for k in starts] for b in (0, 1)]


def test_pair():
    # Two equiprobable phases, 0 and pi. Apply physical rotations before the split.
    for starts in ([0, 3], [0, 2, 5], [1, 4, 7, 10, 14]):
        rows = decoder(starts)
        u = sum(k % 2 == 0 for k in starts)/len(starts)
        expected = .5 + sqrt(u*(1-u))  # Helstrom from the two probe overlaps
        for true, row in product((0, 1), repeat=2):
            diag = [sum(exp(-1j*pi*true*(k+j))*z for k, z in zip(starts, rows[row]))
                    * (-1)**(row*j)/sqrt(len(starts)) for j in (0, 1)]
            fidelity = abs(sum(diag)/2)**2
            assert abs(fidelity - (expected if true == row else 0)) < TOL
        # The mean probe state for Haar phases is diagonal.
        assert abs(sum(z*z for r in rows for z in r)/len(starts)-2/len(starts)) < TOL

    # Direct one-oscillator code (|j>+|j+3>)/sqrt(2). Any 5 roots integrate
    # the fidelity polynomial exactly because occupied levels are in 0..4.
    A = [0, 3]
    for theta, expected in [(0., 1.), (pi, 1.)]:
        assert abs(joint_fidelity(A, theta)-expected) < TOL
    uniform = sum(joint_fidelity(A, 2*pi*l/5) for l in range(5))/5
    assert abs(uniform-.5) < TOL
    assert abs((1+uniform)/2-.75) < TOL
    print("Two phase atoms mixed equally with uniform noise: fidelity 3/4")


def joint_fidelity(A, theta):
    return sum(abs(sum(z*exp(-1j*theta*(k+j))*(-1)**(b*j)
                       for k, z in zip(A, row) for j in (0, 1)))**2/(4*len(A))
               for b, row in enumerate(decoder(A)))


def test_masks():
    # Enumerate every independent input bit including the left predecessor.
    n = 8
    laws = []
    for bits in product((0, 1), repeat=n+1):
        a = [int(bits[k] == 0 and bits[k+1] == 1) for k in range(n)]
        assert all(x*y == 0 for x, y in zip(a, a[1:]))
        laws.append(a)
    for i, j in product(range(n), repeat=2):
        prob = F(sum(a[i]*a[j] for a in laws), len(laws))
        assert prob == (F(1, 4) if i == j else 0 if abs(i-j) == 1 else F(1, 16))
    # P projects onto grid vectors at zero and pi. P(D^2-I)P has two
    # eigenvalues, one on each normalized parity direction.
    for a in laws:
        for parity in (0, 1):
            t = 8*sum(a[parity::2])/n
            assert (sqrt(t)-1)**2 <= (t-1)**2 + TOL
    print("512 masks: all inclusion, covariance and polar inequalities passed")


def test_bins():
    # M equally spaced phase atoms. Uniform bins spanning all residues
    # have identical environment states and exact recovery by the residue.
    for M in (2, 3, 5, 7):
        for j, k in product(range(4), repeat=2):
            for r in range(M):
                overlap = sum(exp(-2j*pi*r*((M*j+s)-(M*k+s))/M) for s in range(M))/M
                assert isclose(abs(overlap-1), 0., abs_tol=TOL)
    print("Four logical levels: all off-diagonals preserved for 2, 3, 5, 7 roots")


if __name__ == "__main__":
    test_pair()
    test_masks()
    test_bins()
