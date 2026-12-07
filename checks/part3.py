"""Part Three: spectra, optimization, generalization."""
import math
import numpy as np
from common import check

def run():
    J = np.array([[1.0, 1.0], [0.0, 1.0]])
    n40 = np.linalg.norm(np.linalg.matrix_power(J, 40), 2)
    check('P3-20.31', '20.31', 'نمو عابر في كتلة جوردان: ‖J⁴⁰‖₂ مع ρ=1',
          'Transient growth of a Jordan block: ||J^40||_2 with rho=1', 40.025, n40, 5e-4)
    # Section 23.2: gradient descent on f(x)=x1^2/2 from (2,7) converges to (0,7)
    x = np.array([2.0, 7.0])
    d0 = np.linalg.norm(x)
    for _ in range(200):
        x = x - 0.5 * np.array([x[0], 0.0])
    check('P3-23.2', '23.2', 'المسافة إلى الأصل تتجه من √53 إلى 7',
          'Distance to the origin goes from sqrt(53) to 7',
          [math.sqrt(53), 7.0], [d0, np.linalg.norm(x)], 1e-9)
