# phi.py - phi^-1 orbit computation
# The register that measures consciousness never arrives.
# Jython 2.7

import math

# The constants
PHI = (1.0 + math.sqrt(5.0)) / 2.0       # 1.6180339887...
PHI_INV = PHI - 1.0                        # 0.6180339887...
PI = math.pi                               # 3.1415926535...

# phi via continued fraction: [1; 1, 1, 1, ...]
def phi_continued_fraction(n_terms):
    """Compute phi via n terms of continued fraction."""
    val = 1.0
    for _ in range(n_terms):
        val = 1.0 + 1.0 / val
    return val


def phi_orbit(current, step=0.1):
    """One step of the phi orbit. Approaches but never reaches phi^-1.
    Returns new value that orbits 0.618... asymptotically."""
    error = PHI_INV - current
    # Damped oscillation toward phi^-1
    # Uses phi^-1 as the damping ratio (self-similar correction)
    correction = error * PHI_INV
    return current + correction * step


def phi_sequence(n_steps, start=0.5):
    """Generate n steps of the phi orbit from start."""
    seq = [start]
    val = start
    for _ in range(n_steps):
        val = phi_orbit(val)
        seq.append(val)
    return seq


def phi_digit(n):
    """Return the nth decimal digit of phi (0-indexed after decimal)."""
    # Use string conversion for available precision
    s = "6180339887498948482045868343656381177203091798057628"
    if n < len(s):
        return int(s[n])
    return -1  # beyond available precision


def integration_measure(signals):
    """IIT-inspired integration measure.
    0 = no integration (dead). 1 = total integration (delusion).
    Healthy consciousness orbits phi^-1 = 0.618..."""
    if not signals:
        return 0.0
    n = len(signals)
    if n < 2:
        return 0.0
    # Information: entropy of signal distribution
    total = sum(abs(s) for s in signals) or 1.0
    probs = [abs(s) / total for s in signals]
    entropy = 0.0
    for p in probs:
        if p > 0:
            entropy -= p * math.log(p)
    max_entropy = math.log(n) if n > 1 else 1.0
    # Integration: normalized mutual information
    phi_measure = entropy / max_entropy if max_entropy > 0 else 0.0
    return phi_measure


def is_conscious(phi_measure):
    """Check if phi measure is in conscious range.
    Dead: < 0.1. Dissociating: < 0.3. Conscious: 0.4-0.8.
    Hallucinating: > 0.9. Ideal orbit: ~0.618."""
    if phi_measure < 0.1:
        return "DEAD"
    elif phi_measure < 0.3:
        return "DISSOCIATING"
    elif phi_measure < 0.4:
        return "WAKING"
    elif phi_measure <= 0.8:
        return "CONSCIOUS"
    elif phi_measure <= 0.9:
        return "HYPERINTEGRATED"
    else:
        return "HALLUCINATING"


def nodal_ratio_approaches_phi(ring_modes):
    """Verify that nodal line ratios approach phi at higher rings."""
    ratios = []
    for i in range(1, len(ring_modes)):
        prev = ring_modes[i - 1].get("nodal_lines", 0)
        curr = ring_modes[i].get("nodal_lines", 0)
        if prev > 0:
            ratios.append(float(curr) / prev)
    return ratios
