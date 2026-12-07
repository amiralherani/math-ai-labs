<p align="center"><img src="docs/assets/social-preview.png" alt="رياضيات الذكاء الاصطناعي والنماذج الحديثة" width="860"></p>

<p align="center">
<a href="https://amiralherani.github.io/math-ai-labs/">الموقع</a> ·
<a href="https://amiralherani.github.io/math-ai-labs/en.html">Website (EN)</a> ·
<a href="docs/assets/brochure_ar.pdf">الكتيّب</a> ·
<a href="docs/assets/brochure_en.pdf">Brochure</a> ·
<a href="RESULTS.md">نتائج الفحوص / Results</a>
</p>

# رياضيات الذكاء الاصطناعي والنماذج الحديثة — الشيفرة المرافقة

سلسلة من خمسة أجزاء للدكتور عامر الهريني، تصدر عن دار الجندي للنشر والتوزيع، وتبني الرياضيات التي يقوم عليها الذكاء الاصطناعي الحديث بناءً متدرجًا: تبدأ بالأعداد والكسور، وتنتهي بالنماذج اللغوية الكبيرة وتدريبها ومحاذاتها وتقييمها وسلامتها. ويرافقها هذا المستودع ليعيد القارئ بنفسه حساب عدد من الأرقام المطبوعة في الكتاب. وفي مقدمة كل جزء قسم بعنوان «المختبرات المرافقة» فيه رمز QR يقود إلى هنا.

<p align="center"><img src="docs/assets/qr/math-ai-labs_QR.svg" alt="QR: github.com/amiralherani/math-ai-labs" width="140"></p>

| الغلاف | الجزء | الفصول | الصفحات |
|---|---|---|---|
| <img src="docs/assets/covers/part1.jpg" width="70"> | **الجزء الأول** — الأساس العددي واللغة الرياضية والجبر الخطي | 1–9 | 416 |
| <img src="docs/assets/covers/part2.jpg" width="70"> | **الجزء الثاني** — الاحتمال والإحصاء ونظرية المعلومات والمشتقات والتدريب العملي | 10–19 | 443 |
| <img src="docs/assets/covers/part3.jpg" width="70"> | **الجزء الثالث** — الطيف والتحسين والتعميم وبناء الشبكات | 20–30 | 441 |
| <img src="docs/assets/covers/part4.jpg" width="70"> | **الجزء الرابع** — الرؤية والتسلسل والانتباه ومعمارية المحوّل | 31–48 | 525 |
| <img src="docs/assets/covers/part5.jpg" width="70"> | **الجزء الخامس** — النماذج اللغوية الكبيرة: التدريب والمحاذاة والاسترجاع والسلامة | 49–61 | 452 |

## ما في المستودع

- `checks/` سكربتات تعيد حساب الأمثلة المحلولة الحتمية في الكتاب، وكل فحص يذكر رقم القسم الذي يرد فيه المثال.
- `run_all.py` يشغّل الفحوص ويكتب `RESULTS.md`، وينتهي برمز خطأ إذا خالف أي حساب الرقم المطبوع.
- `MANIFEST.md` سجل الفصول التي فيها مختبرات، وحالة كل منها.
- `docs/` موقع الكتاب على GitHub Pages، والكتيّب التعريفي بالعربية والإنجليزية.

## التشغيل

```bash
pip install -r requirements.txt
python run_all.py
```

يحتاج Python 3.9 أو أحدث وNumPy. وتشغَّل الفحوص تلقائيًا عند كل دفع عبر GitHub Actions.

## حدود المحتوى الحالي

الفحوص الحالية تخص الحسابات الحتمية، مثل أمثلة Softmax والقناع، وعدد المعاملات، وذاكرة KV Cache، وحدود Wilson، وخطأ TD. أما المختبرات التي تدرّب نماذج ببذور معلنة فتضاف شيفرتها تباعًا، وتبقى نتائجها في الكتاب إلى ذلك الحين تمثيلية كما ينص الكتاب نفسه.

---

## English

*Mathematics of Artificial Intelligence and Modern Models* is a five-part series by Dr. Amir Al-Herani (Dar Al-Jundi for Publishing and Distribution) that builds the mathematics of modern AI step by step, from numbers and fractions to large language models, their training, alignment, evaluation, and safety. It is published in Arabic with a parallel English edition.

<p align="center"><img src="docs/assets/social-preview_en.png" alt="Mathematics of Artificial Intelligence and Modern Models" width="860"></p>

| Cover | Part | Chapters | Pages (English edition) |
|---|---|---|---|
| <img src="docs/assets/covers/part1_en.jpg" width="70"> | **Part One** — Numerical Foundations, Mathematical Language, and Linear Algebra | 1–9 | 481 |
| <img src="docs/assets/covers/part2_en.jpg" width="70"> | **Part Two** — Probability, Statistics, Information Theory, Derivatives, and Practical Training | 10–19 | 500 |
| <img src="docs/assets/covers/part3_en.jpg" width="70"> | **Part Three** — Spectra, Optimization, Generalization, and Network Construction | 20–30 | 506 |
| <img src="docs/assets/covers/part4_en.jpg" width="70"> | **Part Four** — Vision, Sequences, Attention, and the Transformer Architecture | 31–48 | 594 |
| <img src="docs/assets/covers/part5_en.jpg" width="70"> | **Part Five** — Large Language Models: Training, Alignment, Retrieval, and Safety | 49–61 | 514 |

At the front of every part, a section called "Companion Labs" carries a QR code that leads here. This repository lets readers recompute a number of the values printed in the book:

- `checks/` recompute the deterministic worked examples; each check names its book section.
- `run_all.py` runs every check, writes `RESULTS.md`, and fails if any value disagrees with the printed one.
- `MANIFEST.md` lists the chapters that contain labs and the status of each.
- `docs/` holds the book website (GitHub Pages) and the Arabic and English brochures.

Training labs, which train models with stated seeds, will be added chapter by chapter; until then their printed results are representative, as the book states.

## الاستشهاد / Citation

الهريني، عامر. (2026). *رياضيات الذكاء الاصطناعي والنماذج الحديثة* (خمسة أجزاء). القدس: دار الجندي للنشر والتوزيع. ردمك 978-9950-8611-2-1.

Al-Herani, A. (2026). *Mathematics of Artificial Intelligence and Modern Models* (5 parts). Jerusalem: Dar Al-Jundi for Publishing and Distribution. ISBN 978-9950-8611-2-1.

## الحقوق / Rights

© 2026 دار الجندي للنشر والتوزيع. جميع الحقوق محفوظة للناشر.

© 2026 Dar Al-Jundi for Publishing and Distribution. All rights reserved.
