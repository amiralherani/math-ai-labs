"""Part Two: probability, information theory, and training."""
import math
from common import check

def run():
    P = [0.7, 0.2, 0.1]
    Q = [0.6, 0.25, 0.15]
    H = -sum(p * math.log2(p) for p in P)
    HPQ = -sum(p * math.log2(q) for p, q in zip(P, Q))
    KL = sum(p * math.log2(p / q) for p, q in zip(P, Q))
    check('P2-14.18', '14.18', 'الإنتروبيا والإنتروبيا المتقاطعة وKL بالبت',
          'Entropy, cross-entropy and KL in bits',
          [1.156780, 1.189572, 0.032793], [H, HPQ, KL], 5e-7)
    check('P2-14.18b', '14.18', 'الهوية H(P,Q) = H(P) + KL(P‖Q)',
          'Identity H(P,Q) = H(P) + KL(P||Q)', 0.0, HPQ - H - KL, 1e-12)
