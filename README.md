# 🚇 تحليل مواصلات الرياض | Riyadh Transport Analysis

مشروع تحليل بيانات على مدى **3 أيام** و**9 لابات**، يقارن خمس وسائل نقل في الرياض ويتعمّق في **مترو الرياض**.

**🚗 سيارة · 🚇 مترو · 🚌 باص · 📱 تطبيق توصيل · 🚶 مشي**

<p align="center">
  <a href="https://norahalmosa.github.io/SDAIAproject/"><b>🎯 افتح الديمو التفاعلي | Open the Interactive Demo</b></a>
</p>

![Demo preview](assets/demo_preview.png)

> ⚠️ **ملاحظة:** أسماء محطات المترو وتاريخ تشغيله حقيقية، أما **جميع الأرقام فهي افتراضية** لأغراض التدريب.

---

## 📁 محتويات المستودع | Repository Structure

```
SDAIAproject/
├── README.md                     ← هذا الملف
├── notebooks/                    ← الأكواد (Google Colab)
│   ├── Day1_Foundations.ipynb
│   ├── Day2_Deeper_Analysis.ipynb
│   └── Day3_Visualization.ipynb
├── docs/
│   └── index.html                ← الديمو التفاعلي (GitHub Pages)
├── demo/
│   ├── build_demo.py             ← يبني الديمو من نفس بيانات الأكواد
│   └── template.html
├── assets/demo_preview.png
└── requirements.txt
```

| الجزء | الرابط |
|---|---|
| 📓 اليوم الأول | [Day1_Foundations.ipynb](notebooks/Day1_Foundations.ipynb) · [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/norahalmosa/SDAIAproject/blob/main/notebooks/Day1_Foundations.ipynb) |
| 📓 اليوم الثاني | [Day2_Deeper_Analysis.ipynb](notebooks/Day2_Deeper_Analysis.ipynb) · [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/norahalmosa/SDAIAproject/blob/main/notebooks/Day2_Deeper_Analysis.ipynb) |
| 📓 اليوم الثالث | [Day3_Visualization.ipynb](notebooks/Day3_Visualization.ipynb) · [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/norahalmosa/SDAIAproject/blob/main/notebooks/Day3_Visualization.ipynb) |
| 🎯 الديمو | [docs/index.html](docs/index.html) |

---

## 📅 اليوم الأول: الأساسيات | Foundations

| اللاب | ماذا فعلنا | أبرز نتيجة |
|---|---|---|
| **1. من البيانات إلى الأسئلة** | جدول الوسائل الخمس، 5 أسئلة تحليلية، الارتباط، الرسوم | الأغلى أسرع: ارتباط التكلفة بالوقت **-0.84** |
| **2. فحص جودة البيانات** | زرعنا 4 أخطاء (مكرر، ناقص، 999، "BUS") واكتشفناها | قيمة خاطئة واحدة رفعت المتوسط من **38.75** إلى **230.8** |
| **3. شكل البيانات** | توزيع تقييم الراحة، ثبات وقت المشوار، المتوسط مقابل الوسيط | مشوار ذروة رفع المتوسط إلى **44** والوسيط **25** |

## 📅 اليوم الثاني: تحليل أعمق | Deeper Analysis

| اللاب | ماذا فعلنا | أبرز نتيجة |
|---|---|---|
| **1. الركاب ومواقف المحطات** | ربط جدولين (18,250 صف)، الشفافية، الارتباط حسب التجميع | الارتباط **0.88** يوميًا و **0.91** أسبوعيًا |
| **2. شكاوى المحطات** | العدد مقابل المعدّل لكل 1000 راكب، شروط النشر | الأعلى بالعدد ليس الأعلى بالمعدّل، والعيّنات الصغيرة تُحجب |
| **3. الزمن والمواسم** | المؤشر الموسمي، الفعلي مقابل المتوقع، مفارقة سمبسون | كل فئة تحسّن رضاها لكن الرضا الكلي نزل من **4.01** إلى **3.86** |

## 📅 اليوم الثالث: فن الرسم | The Art of Visualization

| اللاب | ماذا فعلنا | أبرز نتيجة |
|---|---|---|
| **1. كيف تغيّر الرسمة القرار؟** | رسمة أساسية ← مرتبة ← طبقات (Lollipop) ← أعمدة | الترتيب والحجم يكشفان ما لا تكشفه الرسمة الأساسية |
| **2. مقياس موحّد أم مستقل؟** | رسمة مزدحمة ← Small Multiples بمقياسين | الموحّد يكشف الأحجام والمستقل يكشف الأنماط |
| **3. رسوم صادقة للجميع** | المحور المضلّل، المجموع التراكمي، ألوان آمنة ورسم بلغتين | التراكمي يخفي نزول مشاوير السيارة |

---

## 🛠️ الأدوات | Tools

`Python` · `Pandas` · `NumPy` · `Matplotlib` · `Seaborn` · `Plotly` · `Google Colab`

## ▶️ طريقة التشغيل | How to Run

**على Google Colab:** اضغط زر **Open in Colab** بجانب أي يوم، ثم من القائمة: `Runtime → Run all`.

**على جهازك:**
```bash
pip install -r requirements.txt
jupyter notebook notebooks/
```

**إعادة بناء الديمو:**
```bash
python demo/build_demo.py
```

## 🎨 الهوية البصرية | Visual Identity

| اللون | الاستخدام |
|---|---|
| `teal` | اللون الأساسي |
| `mediumpurple` | اللون الثاني |
| `crimson` | التنبيه والتمييز |
| `goldenrod` | تحت المتوسط |

وفي رسم اللغتين استخدمنا مجموعة ألوان **Bright** من Paul Tol، وهي آمنة لعمى الألوان.

## 🤝 الأمانة العلمية | Academic Integrity

اخترتُ فكرة المشروع وطبّقتُ جميع اللابات على Google Colab وفسّرتُ نتائجها،
واستعنتُ بأداة ذكاء اصطناعي (Claude) في الجوانب التقنية المساندة: توضيح بعض الأكواد، وتنظيم المستودع، وبناء صفحة الديمو.

I chose the project idea, completed all labs in Google Colab, and interpreted the results.
An AI assistant (Claude) supported the technical side: clarifying parts of the code,
organizing the repository, and building the demo page.

## 📚 المصادر | Sources

- تاريخ تشغيل مترو الرياض (1 ديسمبر 2024): [Saudi Gazette](https://saudigazette.com.sa/article/647412) · [Arab News](https://www.arabnews.com/node/2583142)
- ألوان آمنة لعمى الألوان: [Paul Tol's Colour Schemes](https://personal.sron.nl/~pault/)

---

<p align="center">صُنع خلال الكورس باستخدام Python 🐍</p>
