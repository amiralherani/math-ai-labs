"""Part Five: decoding, KV cache, alignment, evaluation, release gates."""
import math
from common import check, wilson_upper

def run():
    check('P5-51.9', '51.9', 'احتمال المسارين A ثم EOS وB ثم EOS', 'Path probabilities A,EOS and B,EOS',
          [0.18, 0.36], [0.60 * 0.30, 0.40 * 0.90], 1e-12)
    p = [0.5, 0.3, 0.15, 0.05]
    topk = [x / sum(p[:2]) for x in p[:2]]
    check('P5-51.50-6', '51.50', 'Top-k مع k=2', 'Top-k with k=2', [0.625, 0.375], topk, 1e-12)
    cum, keep = 0.0, []
    for x in p:
        keep.append(x); cum += x
        if cum >= 0.9 - 1e-12:
            break
    topp = [x / sum(keep) for x in keep]
    check('P5-51.50-7', '51.50', 'Top-p مع p=0.9', 'Top-p with p=0.9', [0.526, 0.316, 0.158], topp, 6e-4)
    per_pos = 2 * 2 * 2 * 2
    check('P5-52.13', '52.13', 'مخزون KV من ثلاثة مواضع إلى أربعة', 'KV store from three to four positions',
          [48, 64], [3 * per_pos, 4 * per_pos], 0)
    gib = lambda hkv: 2 * 1 * 32 * 32768 * hkv * 128 * 2 / 2**30
    check('P5-52.15', '52.15', 'ذاكرة KV عند 32K: MHA وGQA-8 وMQA', 'KV memory at 32K: MHA, GQA-8, MQA',
          [16.0, 4.0, 0.5], [gib(32), gib(8), gib(1)], 1e-9)
    sig = 1 / (1 + math.exp(-1.5))
    check('P5-55.17', '55.17', 'تفضيل Bradley–Terry عند فرق 1.5', 'Bradley-Terry preference at a gap of 1.5',
          0.818, sig, 6e-4)
    r, v, v2, g = 1.0, 0.4, 0.8, 0.9
    check('P5-54.45', '54.45', 'خطأ TD في نهاية حقيقية وعند قطع العينة', 'TD error at a true end and at truncation',
          [0.60, 1.32], [r - v, r + g * v2 - v], 1e-12)
    m = [4 / 6, 1 / 6, 1 / 6]
    check('P5-53.50', '53.50', 'Semantic Entropy لمجموعات 4 و1 و1', 'Semantic entropy for groups 4,1,1',
          0.8676, -sum(x * math.log(x) for x in m), 5e-5)
    check('P5-50.10', '50.10', 'حد الخسارة لغموض ثنائي متوازن وPerplexity', 'Loss floor for balanced ambiguity and perplexity',
          [0.693, 2.0], [math.log(2), math.exp(math.log(2))], 5e-4)
    check('P5-60.48', '60.48', 'حدا Wilson الأعليان لـ21/1000 و0/1000', 'Wilson upper bounds for 21/1000 and 0/1000',
          [0.032, 0.0038], [wilson_upper(21, 1000), wilson_upper(0, 1000)], 6e-4)
    check('P5-61.32', '61.32', 'ميزانية الخطأ لتوافر 99.9% على 30 يومًا', 'Error budget for 99.9% availability over 30 days',
          43.2, (1 - 0.999) * 30 * 24 * 60, 1e-9)
