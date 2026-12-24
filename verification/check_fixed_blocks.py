"""Check finite fixed-block quantities using number-basis Kraus maps and coset counting."""

from fractions import Fraction
from itertools import product

import numpy as np

TOL = 2e-11


def check_three_uses():
    """Enumerate all translations, building cosets by the diagonal subgroup itself."""
    for q in (3, 6, 9, 12, 24):
        d = q // 3
        unseen = set(product(range(q), repeat=3))
        numerator = 0
        counts = [0] * 4
        while unseen:
            x = next(iter(unseen))
            coset = [tuple((a + t) % q for a in x) for t in range(0, q, 3)]
            for word in coset:
                unseen.remove(word)
            w = min(sum(a != 0 for a in word) for word in coset)
            counts[w] += 1
            numerator += (q + 1) ** (3 - w)
        assert counts == [1, 3 * (q - 1), 19 * d * d - 3 * q + 2, 8 * d * d]
        score = Fraction(numerator, (2 * q) ** 3)
        assert score == Fraction(55, 72) + Fraction(3, 4 * q) - Fraction(1, 8 * q * q)
        assert score > Fraction(3, 4)
        print(f"Cyclic code  q={q:2d}  d={d}  fidelity={score}")


def walsh(q):
    return np.array([[(-1) ** (x & z).bit_count() for z in range(q)]
                     for x in range(q)]) / np.sqrt(q)


def classical_scores():
    """Kraus traces for three four-level modes using physical number projectors."""
    q = 4
    words = list(product(range(q), repeat=3))
    basis = [(i, j, i ^ j) for i, j in product(range(q), repeat=2)]
    d = len(basis)

    def sign(w, z):
        return (-1) ** sum((a & b).bit_count() for a, b in zip(w, z))

    def translate(w, i, s):
        return tuple(a ^ (s if i == j else 0) for j, a in enumerate(w))

    # Entries of the encoder-decoder product before applying the projectors.
    # The two Walsh factors together contribute a denominator q**3.
    traces = {}
    for i, s in product(range(3), range(q)):
        traces[i, s] = [sum(sign(w, z) * sign(translate(w, i, s), z)
                            for w in basis) for z in words]
    total_blind = total_known = Fraction(0)
    for bits in product(range(2), repeat=3):
        subset = tuple(i for i, b in enumerate(bits) if b)
        chosen = subset[0] if subset else 0
        scores = {}
        for i in {0, chosen}:
            numerator = 0
            for s in range(q):
                by_outcome = {}
                for z, value in zip(words, traces[i, s]):
                    key = tuple(z[j] for j in subset)
                    by_outcome[key] = by_outcome.get(key, 0) + value
                numerator += sum(v * v for v in by_outcome.values())
            score = Fraction(numerator, d * d * q**6)
            assert score == Fraction(1, q ** (len(subset) - (i in subset)))
            scores[i] = score
        total_blind += scores[0] / 8
        total_known += scores[chosen] / 8
    erased = (total_blind + 2 * total_known) / 3
    assert (total_blind, total_known, erased) == (
        Fraction(25, 64), Fraction(77, 128), Fraction(17, 32))
    print("Classical reports  blind, known, erased with probability 1/3:",
          total_blind, total_known, erased)


def close(a, b):
    np.testing.assert_allclose(a, b, atol=TOL, rtol=0)


def spectral_overlap(a, b):
    p, u = np.linalg.eigh(a)
    q, v = np.linalg.eigh(b)
    return np.sum(np.minimum(p[:, None], q[None, :]) * np.abs(u.conj().T @ v)**2)


def pair_scores(flags, axes):
    """Build recovery Kraus maps on both oscillators and the flag, then dephase."""
    q = 4
    w = walsh(q)
    enc = np.column_stack([np.kron(v, v) for v in w])
    close(enc.conj().T @ enc, np.eye(q))

    dec = []
    for s, axis in enumerate(axes):
        _, vectors = np.linalg.eigh(axis)
        for guess in (0, 1):
            bra = vectors[:, 1 - guess].conj()
            rows = []
            for x in range(q):
                i, j = (x ^ s, x) if guess == 0 else (x, x ^ s)
                rows.append(np.kron(np.kron(w[i], w[j]), bra))
            dec.append(np.stack(rows))
    close(sum(k.conj().T @ k for k in dec), np.eye(2 * q * q))

    scores = []
    for site, flag in enumerate(flags):
        p, vectors = np.linalg.eigh(flag)
        trace_sum = 0.0
        completeness = np.zeros((q, q), complex)
        for z in range(q):
            projector = np.diag(np.arange(q) == z)
            mask = (np.kron(projector, np.eye(q)) if site == 0 else
                    np.kron(np.eye(q), projector))
            for weight, state in zip(p, vectors.T):
                if weight < TOL:
                    continue
                output = np.sqrt(weight) * np.kron(mask @ enc, state[:, None])
                for k in dec:
                    logical = k @ output
                    trace_sum += abs(np.trace(logical))**2
                    completeness += logical.conj().T @ logical
        close(completeness, np.eye(q))
        scores.append(trace_sum / q**2)
    omega = spectral_overlap(*flags)
    # Here R = 1, D = d = 4. Test the pair loss bound.
    assert 2 - sum(scores) >= omega * 9 / 80 - TOL
    return scores, omega


def quantum_scores():
    x = np.array([[0, 1], [1, 0]])
    y = np.array([[0, -1j], [1j, 0]])
    z = np.diag([1, -1])
    ident = np.eye(2)
    radius = 0.6
    mixed = ((ident + radius*x) / 2, (ident + radius*y) / 2)
    # Incompatible flag measurements for different nonzero syndromes.
    scores, omega = pair_scores(mixed, [z, (x-y)/np.sqrt(2), x, -y])
    close(scores, 5/8 + radius * (1 + 1/np.sqrt(2)) / 8)
    close(omega, 0.7)
    # Tensoring either flag with the same uninformative mixed register.
    for size in (2, 5, 12):
        close(spectral_overlap(*(np.kron(a, np.eye(size)/size) for a in mixed)), omega)
    print(f"Mixed quantum flags  both scores={scores[0]:.12f}  overlap={omega:.4f}")

    for c in (0, 1/16, 0.6, 1):
        u = np.sqrt(1-c*c)
        pure = ((ident + c*x + u*z)/2, (ident + c*x - u*z)/2)
        scores, omega = pair_scores(pure, [z] * 4)
        error = (1-u)/2
        close(omega, c*c)
        close(scores, 1 - 3*error/4)
        print(f"Pure quantum flags  c={c:.4f}  total loss={2-sum(scores):.12f}")


if __name__ == "__main__":
    check_three_uses()
    classical_scores()
    quantum_scores()
