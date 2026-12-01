# المواد المرافقة لكتاب «المعادلات التفاضلية العادية مع بايثون»

[![tests](https://github.com/hafez1234/ODE-Python-Book/actions/workflows/tests.yml/badge.svg)](https://github.com/hafez1234/ODE-Python-Book/actions/workflows/tests.yml)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](LICENSE.md)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24510923.svg)](https://doi.org/10.5281/zenodo.24510923)

**تأليف:** د. محمد عبد العزيز (جامعة النيلين) — د. حافظ إبراهيم (جامعة إفريقيا العالمية، وجامعة كمبالا العالمية)

هذا المستودع يرافق الكتاب. يحوي كل البرامج التي تظهر فيه، ودفاتر Jupyter جاهزة للتشغيل في المتصفح، وحلول التمارين البرمجية.

## المحتويات

| المجلد | المحتوى |
|---|---|
| `notebooks/` | دفتر لكل فصل (ch00 … ch13)، يضم برامج الفصل بالترتيب الذي تظهر به في الكتاب مع عناوينها |
| `programs/` | البرامج نفسها ملفات `.py` مستقلة، مرتبة بالفصول، مع ملف التنسيق `matplotlibrc` |
| `solutions/` | حل لكل تمرين برمجي (المشار إليه بأيقونة بايثون في الكتاب)، واسم الملف رقم التمرين: `solutions/ch04/ex21.py` هو حل التمرين 21 من الفصل 4 |

## التشغيل دون تثبيت أي شيء (Google Colab)
اضغط زر الفصل في الجدول، فيُفتح دفتره في المتصفح. شغّل خلية الإعداد الأولى، ثم أي برنامج.
المكتبات المطلوبة (NumPy وSciPy وSymPy وMatplotlib) موجودة مسبقاً في Colab. ولحفظ تعديلاتك اختر «ملف ← حفظ نسخة في Drive».

| الفصل | العنوان | الدفتر |
|---|---|---|
| 0 | رحلتك الأولى مع بايثون | [![افتح في Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hafez1234/ODE-Python-Book/blob/main/notebooks/ch00.ipynb) |
| 1 | مدخل إلى المعادلات التفاضلية | [![افتح في Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hafez1234/ODE-Python-Book/blob/main/notebooks/ch01.ipynb) |
| 2 | طرق الحل التحليلية لمعادلات الرتبة الأولى | [![افتح في Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hafez1234/ODE-Python-Book/blob/main/notebooks/ch02.ipynb) |
| 3 | النمذجة بمعادلات الرتبة الأولى | [![افتح في Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hafez1234/ODE-Python-Book/blob/main/notebooks/ch03.ipynb) |
| 4 | التحليل النوعي والطرق العددية | [![افتح في Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hafez1234/ODE-Python-Book/blob/main/notebooks/ch04.ipynb) |
| 5 | النظرية العامة للمعادلات الخطية | [![افتح في Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hafez1234/ODE-Python-Book/blob/main/notebooks/ch05.ipynb) |
| 6 | المعادلات الخطية ذات المعاملات الثابتة | [![افتح في Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hafez1234/ODE-Python-Book/blob/main/notebooks/ch06.ipynb) |
| 7 | طريقة المؤثرات التفاضلية | [![افتح في Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hafez1234/ODE-Python-Book/blob/main/notebooks/ch07.ipynb) |
| 8 | تطبيقات: الاهتزازات والدوائر الكهربائية | [![افتح في Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hafez1234/ODE-Python-Book/blob/main/notebooks/ch08.ipynb) |
| 9 | حل المعادلات التفاضلية بالمتسلسلات | [![افتح في Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hafez1234/ODE-Python-Book/blob/main/notebooks/ch09.ipynb) |
| 10 | تحويل لابلاس | [![افتح في Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hafez1234/ODE-Python-Book/blob/main/notebooks/ch10.ipynb) |
| 11 | أنظمة المعادلات التفاضلية الخطية | [![افتح في Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hafez1234/ODE-Python-Book/blob/main/notebooks/ch11.ipynb) |
| 12 | الأنظمة غير الخطية والنمذجة في العلوم | [![افتح في Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hafez1234/ODE-Python-Book/blob/main/notebooks/ch12.ipynb) |
| 13 | مسائل القيم الحدية | [![افتح في Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hafez1234/ODE-Python-Book/blob/main/notebooks/ch13.ipynb) |

## التشغيل على حاسوبك
```bash
pip install -r requirements.txt
jupyter notebook notebooks/        # الدفاتر
cd programs && python ch04/harvesting.py   # أو أي برنامج مستقل
```
شغّل البرامج المستقلة من داخل مجلد `programs/` ليُقرأ ملف التنسيق `matplotlibrc` تلقائياً.

## ملاحظة للمدرسين
- الحلول منشورة هنا للطلاب ليقارنوا بها حلولهم **بعد** المحاولة، وهي نقطة انطلاق للنقاش لا بديل عن محاولة الطالب. إن أردت استعمال تمرين برمجي واجباً مقوَّماً فغيّر معطياته (الثوابت أو الشروط الابتدائية).
- تمارين «(تفسير)» في الكتاب مقصودة لتقييم الفهم، ولا تُحل بتشغيل برنامج أو بسؤال مساعد ذكي.
- لتحديث الدفاتر بعد أي تعديل في برامج الكتاب: `python tools/make_notebooks.py` من جذر مشروع الكتاب.

## التحقق الآلي
عند كل تحديث للمستودع (وفي أول كل شهر) يشغّل GitHub كل البرامج وحلول التمارين والدفاتر على إصدارين من المكتبات
(الأحدث، وNumPy 2.2 / SciPy 1.15)، وتظهر النتيجة في الشارة أعلى الصفحة. وللتحقق على حاسوبك:
```bash
python check_all.py              # البرامج والحلول
python check_all.py --notebooks  # والدفاتر أيضاً
```
الإصدارات التي وُلّدت بها مخرجات الكتاب المطبوعة في `requirements-lock.txt`.

## التصويبات والبلاغات
التصويبات المعروفة في [ERRATA.md](ERRATA.md). إن وجدت خطأً في الكتاب أو في برنامج فافتح بلاغاً (Issue) واذكر الصفحة أو اسم الملف.

## الاستشهاد
للاستشهاد بالمواد المرافقة استعمل زر «Cite this repository» في هذه الصفحة (من الملف `CITATION.cff`)، أو المعرّف الدائم [doi:10.5281/zenodo.24510923](https://doi.org/10.5281/zenodo.24510923) الذي يشير دائماً إلى أحدث إصدار.

## الترخيص
الكتاب ومواده المرافقة مرخصة بموجب رخصة المشاع الإبداعي **CC BY-NC-SA 4.0** (نسب المصنف – غير تجاري – الترخيص بالمثل). © 2026 المؤلفان.

---

# Companion materials — *Ordinary Differential Equations with Python* (Arabic)

All 140 programs of the book (`programs/`), one Jupyter notebook per chapter runnable in Google Colab (`notebooks/`, see the table above), and worked solutions to every programming exercise (`solutions/chXX/exN.py`). Requirements: NumPy, SciPy, SymPy, Matplotlib (`pip install -r requirements.txt`; the exact versions used for the printed outputs are in `requirements-lock.txt`). Every push is tested automatically (`python check_all.py --notebooks`). Cite via `CITATION.cff` or the Zenodo DOI of each release. License: [CC BY-NC-SA 4.0](LICENSE.md).
