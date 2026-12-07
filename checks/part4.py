"""Part Four: attention, Transformer arithmetic, lab summaries."""
import statistics
from common import check, softmax

def run():
    e = [1.2, -0.4, 2.1, 0.3]
    h = [2, 5, -1, 4]
    a = softmax(e)
    c = sum(w * v for w, v in zip(a, h))
    check('P4-36.27', '36.27', 'أوزان Softmax لأربع درجات', 'Softmax weights for four scores',
          [0.246, 0.050, 0.605, 0.100], a, 6e-4)
    check('P4-36.28a', '36.28', 'متجه السياق بالأوزان غير المقرّبة', 'Context with unrounded weights',
          0.535, c, 6e-4)
    am = softmax([e[0], e[1], e[3]])
    cm = sum(w * v for w, v in zip(am, [h[0], h[1], h[3]]))
    check('P4-36.28b', '36.28', 'حجب المفتاح الثالث يعيد توزيع الأوزان', 'Masking the third key',
          [0.622, 0.126, 0.253, 2.882], am + [cm], 6e-4)
    D = 512
    check('P4-39.31', '39.31', 'معاملات MHA عند D=512 مع أربعة انحيازات',
          'MHA parameters at D=512 with four biases', 1050624, 4 * (D * D + D), 0)
    d, blocks = 24, 3
    gelu = blocks * 2 * d * (4 * d)
    swiglu = blocks * 3 * d * 64
    check('P4-47.27', '47.27', 'أوزان FFN في ثلاث كتل دون Bias: GELU 4× وSwiGLU',
          'FFN weights in three blocks without bias: GELU 4x and SwiGLU', [13824, 13824], [gelu, swiglu], 0)
    accs = [100.0, 98.25, 95.25]
    check('P4-33.45', '33.45', 'متوسط ثلاث بذور وانحرافها الوصفي (قسمة على 3)',
          'Mean and descriptive spread of three seeds (divide by 3)',
          [97.83, 1.96], [statistics.mean(accs), statistics.pstdev(accs)], 6e-3)
    check('P4-41.48', '41.48', 'مستوى التخمين على ستة أرقام وEOS معلوم',
          'Guessing level over six digits and a known EOS', 0.2286, (6 * 0.1 + 1) / 7, 5e-5)
