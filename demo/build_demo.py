"""
Build the interactive demo (docs/index.html).

The data below is copied as-is from the lab notebooks, so the demo shows
exactly the same numbers. Run:  python demo/build_demo.py
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from plotly.offline import get_plotlyjs

# ---------- Project palette ----------
TEAL, PURPLE, CRIMSON, GOLD, SLATE = "#008080", "#9370DB", "#DC143C", "#DAA520", "#708090"
FONT = "Tajawal, 'Segoe UI', sans-serif"


def style(fig, height=420, left=60, **kw):
    fig.update_layout(
        template="plotly_white", height=height, font=dict(family=FONT, size=13),
        margin=dict(l=left, r=30, t=60, b=50), paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)", hoverlabel=dict(font_family=FONT),
        legend=dict(orientation="h", y=-0.18), **kw)
    fig.update_xaxes(automargin=True)
    fig.update_yaxes(automargin=True)
    return fig


CARDS = []  # (day, title_ar, title_en, insight, [(label, fig)])


def card(day, title_ar, title_en, insight, variants):
    CARDS.append(dict(day=day, ar=title_ar, en=title_en, insight=insight,
                      variants=[(lbl, json.loads(f.to_json())) for lbl, f in variants]))


# =====================================================================
# DAY 1 — Lab 1: five transport modes
# =====================================================================
df = pd.DataFrame({
    "transport": ["Car", "Metro", "Bus", "Ride app", "Walking"],
    "time_min": [25, 35, 50, 22, 45],
    "cost_sar": [15, 6, 4, 35, 0],
    "comfort": [5, 4, 2, 5, 1],
})
metric_info = {"time_min": ("الوقت (دقيقة)", TEAL), "cost_sar": ("التكلفة (ريال)", PURPLE),
               "comfort": ("الراحة (1-5)", GOLD)}
variants = []
for m, (lbl, col) in metric_info.items():
    d = df.sort_values(m)
    f = go.Figure(go.Bar(x=d[m], y=d["transport"], orientation="h", marker_color=col,
                         text=d[m], textposition="outside"))
    variants.append((lbl, style(f, title=f"{lbl} حسب الوسيلة", xaxis_title=m)))
card(1, "مقارنة وسائل النقل", "Comparing Transport Modes",
     "تطبيق التوصيل الأسرع والأغلى، والباص الأبطأ والأرخص بعد المشي.", variants)

metrics = ["time_min", "cost_sar", "comfort"]
corr = df[metrics].corr().round(2)
f_heat = go.Figure(go.Heatmap(z=corr.values, x=metrics, y=metrics, zmin=-1, zmax=1,
                              colorscale="Purples", text=corr.values, texttemplate="%{text}"))
f_sc = go.Figure(go.Scatter(x=df["cost_sar"], y=df["time_min"], mode="markers+text",
                            text=df["transport"], textposition="top center",
                            marker=dict(size=16, color=PURPLE)))
card(1, "هل الأغلى أسرع؟", "Correlation",
     "ارتباط التكلفة بالوقت -0.84: كل ما زادت التكلفة قلّ وقت المشوار.",
     [("خريطة الارتباط", style(f_heat, title="Correlation Heatmap")),
      ("التكلفة مقابل الوقت", style(f_sc, title="Cost vs Time", xaxis_title="cost_sar",
                                    yaxis_title="time_min"))])

# Day 1 — Lab 2: data quality
raw = df.copy()
raw["trip_id"] = range(1, len(raw) + 1)
raw["cost_sar"] = raw["cost_sar"].astype(float)
raw.loc[0, "cost_sar"] = None
raw.loc[3, "time_min"] = 999
raw.loc[2, "transport"] = "BUS"
raw = pd.concat([raw, raw.iloc[[1]]], ignore_index=True)
d = raw.drop_duplicates().copy()
before = d["time_min"].mean()
after = d.loc[d["time_min"] != 999, "time_min"].mean()
profile = pd.DataFrame({"Metric": ["Total Rows", "Unique Keys", "Duplicates"],
                        "Count": [len(raw), raw["trip_id"].nunique(), raw.duplicated().sum()]})
f_prof = go.Figure(go.Bar(x=profile["Count"], y=profile["Metric"], orientation="h",
                          marker_color=[TEAL, PURPLE, CRIMSON], text=profile["Count"],
                          textposition="outside"))
f_mean = go.Figure(go.Bar(x=["Before", "After"], y=[before, after], marker_color=[CRIMSON, TEAL],
                          text=[f"{before:.2f}", f"{after:.2f}"], textposition="outside"))
card(1, "فحص جودة البيانات", "Data Quality",
     "قيمة خاطئة واحدة (999 دقيقة) رفعت متوسط الوقت من 38.75 إلى 230.8.",
     [("المتوسط قبل وبعد", style(f_mean, title="Mean Time Before vs After Excluding 999",
                                 yaxis_title="Mean Time (min)")),
      ("الصفوف المكررة", style(f_prof, title="Data Profiling"))])

# Day 1 — Lab 3: centre & spread
cost = pd.Series([20, 25, 25, 30, 120])
f_cost = go.Figure(go.Bar(x=["T1", "T2", "T3", "T4", "T5"], y=cost, marker_color=TEAL,
                          name="Trip cost"))
f_cost.add_hline(y=cost.mean(), line_color=CRIMSON, annotation_text=f"Mean {cost.mean():.0f}")
f_cost.add_hline(y=cost.median(), line_color=GOLD, annotation_text=f"Median {cost.median():.0f}",
                 annotation_position="bottom right")
comfort = [1]*1 + [2]*3 + [3]*6 + [4]*7 + [5]*3
f_hist = go.Figure(go.Histogram(x=comfort, marker_color=PURPLE, xbins=dict(start=0.5, end=5.5, size=1)))
times = pd.DataFrame({"Car": [20, 20, 30, 30, 40], "Metro": [30, 30, 30, 40, 40],
                      "Bus": [40, 50, 50, 60, 60]})
f_box = go.Figure([go.Box(y=times[c], name=c, marker_color=col)
                   for c, col in zip(times.columns, [TEAL, PURPLE, GOLD])])
card(1, "المتوسط مقابل الوسيط", "Centre & Spread",
     "مشوار ذروة واحد رفع المتوسط إلى 44 ريال، والوسيط 25 يعبّر عن الواقع أكثر.",
     [("تكلفة تطبيق التوصيل", style(f_cost, title="Ride App - Trip Cost", yaxis_title="SAR")),
      ("راحة المترو", style(f_hist, title="Metro - Comfort Ratings", xaxis_title="Rating",
                            yaxis_title="Riders")),
      ("ثبات وقت المشوار", style(f_box, title="Trip Time Comparison", yaxis_title="Minutes"))])

# =====================================================================
# DAY 2 — Lab 1: riders vs parking (same seed & settings as notebook)
# =====================================================================
np.random.seed(7)
num_days, num_stations = 730, 25
dates = pd.date_range("2024-01-01", periods=num_days)
riders = pd.DataFrame({"date": dates, "riders_k": np.random.randint(60, 400, num_days)})
park = pd.DataFrame({"date": np.repeat(dates, num_stations),
                     "station_id": np.tile(range(1, num_stations + 1), num_days),
                     "spots": np.random.randint(80, 500, num_days * num_stations)})
md = park.merge(riders, on="date", how="left")
rate = np.clip(md["riders_k"] / 450 + np.random.normal(0, 0.12, len(md)), 0, 1)
md["spots_used"] = (md["spots"] * rate).astype(int)
md["rate"] = md["spots_used"] / md["spots"]

alphas = [1, 0.3, 0.08]
variants = []
for a in alphas:
    f = go.Figure(go.Scattergl(x=md["riders_k"], y=(md["rate"] * 100).round(1), mode="markers",
                               marker=dict(size=4, color=TEAL, opacity=a), hoverinfo="skip"))
    variants.append((f"شفافية {a}", style(f, title=f"Riders vs Parking Occupancy (alpha={a})",
                                          xaxis_title="Metro Riders (thousands)",
                                          yaxis_title="Parking Occupancy (%)")))
card(2, "الركاب ومواقف المحطات", "Transparency",
     f"{len(md):,} نقطة! بدون شفافية تطلع بقعة، ومع الشفافية يبان الاتجاه الصاعد.", variants)

daily = md.groupby("date").agg({"riders_k": "first", "rate": "mean"})
levels = {"Station-Day": md["riders_k"].corr(md["rate"])}
for p, name in [("D", "Daily"), ("W", "Weekly"), ("MS", "Monthly")]:
    w = daily.resample(p).agg({"riders_k": "sum", "rate": "mean"})
    levels[name] = w["riders_k"].corr(w["rate"])
f_lv = go.Figure(go.Bar(x=list(levels), y=list(levels.values()),
                        marker_color=[TEAL, PURPLE, GOLD, CRIMSON],
                        text=[f"{v:.2f}" for v in levels.values()], textposition="outside"))
card(2, "الارتباط حسب مستوى التجميع", "Correlation by Aggregation",
     "كل ما جمّعنا البيانات أكثر زاد الارتباط، لأن التجميع يلغي الضجيج.",
     [("المقارنة", style(f_lv, title="Correlation Comparison", yaxis_range=[0, 1.1]))])

# Day 2 — Lab 2: complaints
stations = ["Olaya", "King Khalid Airport", "King Saud University", "KAFD",
            "King Fahd Sport City", "National Museum", "Qasr Al Hokm",
            "Al Nakheel Mall", "Ministry of Education"]
data = pd.DataFrame({"station": stations,
                     "complaints": [640, 410, 300, 280, 260, 190, 175, 120, 95],
                     "riders": [185000, 61000, 72000, 98000, 23000, 31000, 18000, 40000, 11000]})
data["rate"] = data["complaints"] / data["riders"] * 1000
bc = data.sort_values("complaints")
br = data.sort_values("rate")
f_cnt = go.Figure(go.Bar(x=bc["complaints"], y=bc["station"], orientation="h", marker_color=TEAL,
                         text=bc["complaints"], textposition="outside"))
f_rt = go.Figure(go.Bar(x=br["rate"].round(2), y=br["station"], orientation="h",
                        marker_color=PURPLE, text=br["rate"].round(2), textposition="outside"))
card(2, "العدد أم المعدّل؟", "Count vs Rate",
     "العليا الأولى بالعدد، لكن مدينة الملك فهد الرياضية الأعلى بالمعدّل (11.3 لكل 1000 راكب).",
     [("بالعدد", style(f_cnt, height=460, left=175, title="Ranking by Complaint Count")),
      ("بالمعدّل", style(f_rt, height=460, left=175, title="Complaints per 1,000 Riders"))])

types = pd.DataFrame({"rider_type": ["Event Fan", "Commuter", "Student", "Tourist", "Family"],
                      "complaints": [150, 60, 35, 7, 8],
                      "riders": [13000, 6200, 2900, 380, 520]})
types["rate"] = types["complaints"] / types["riders"] * 1000
allowed = (types["complaints"] >= 15) & (types["riders"] >= 1500)
t = types.assign(ok=allowed).sort_values("rate", ascending=False)
f_all = go.Figure(go.Bar(x=t["rider_type"], y=t["rate"].round(1), marker_color=TEAL,
                         text=t["rate"].round(1), textposition="outside"))
f_pub = go.Figure(go.Bar(x=t["rider_type"], y=t["rate"].round(1),
                         marker_color=[TEAL if o else "#cfcfcf" for o in t["ok"]],
                         text=[f"{r:.1f}" if o else "محجوب" for r, o in zip(t["rate"], t["ok"])],
                         textposition="outside"))
card(2, "شروط النشر", "Publication Rules",
     "السياح والعوائل الأعلى معدّلًا، لكن عيّنتهم صغيرة (أقل من 15 شكوى و1500 راكب) فانحجبوا.",
     [("كل المعدلات", style(f_all, title="King Fahd Sport City - Rates by Rider Type")),
      ("بعد شروط النشر", style(f_pub, title="Published vs Withheld"))])

# Day 2 — Lab 3: seasonality
monthly = [3600000, 3700000, 3300000, 3500000, 3800000, 3000000,
           2600000, 2700000, 3900000, 4200000, 4400000, 4300000]
boost = {"2025-11": 0.22, "2026-02": 0.15, "2026-11": 0.25}
dts = pd.date_range("2025-01-01", periods=24, freq="MS")
rd = pd.DataFrame({"date": dts, "year": dts.year, "month": dts.month})
rd["riders"] = [round(monthly[x.month - 1] * 1.12 ** (x.year - 2025) *
                      (1 + boost.get(x.strftime("%Y-%m"), 0))) for x in dts]
rd["baseline"] = [monthly[m - 1] * 1.10 ** (y - 2025) for m, y in zip(rd["month"], rd["year"])]
rd["excess"] = (rd["riders"] - rd["baseline"]) / rd["baseline"] * 100
high = rd[rd["excess"] > 12]
months = list(dts[:12].strftime("%b"))
f_year = go.Figure([go.Scatter(x=months, y=g["riders"] / 1e6, name=str(y), mode="lines+markers",
                               line=dict(color=c, width=3))
                    for (y, g), c in zip(rd.groupby("year"), [TEAL, PURPLE])])
season = rd[rd["year"] == 2025]
si = season["riders"] / season["riders"].mean()
f_si = go.Figure(go.Bar(x=months, y=si.round(2), text=si.round(2), textposition="outside",
                        marker_color=[TEAL if v >= 1 else GOLD for v in si]))
f_si.add_hline(y=1, line_dash="dash", line_color=CRIMSON)
f_exp = go.Figure([
    go.Scatter(x=rd["date"], y=rd["riders"], name="Actual", line=dict(color=TEAL, width=3)),
    go.Scatter(x=rd["date"], y=rd["baseline"], name="Expected", line=dict(color=PURPLE, dash="dash")),
    go.Scatter(x=high["date"], y=high["riders"], mode="markers+text", name="> +12%",
               marker=dict(color=CRIMSON, size=13), text=[f"+{v:.0f}%" for v in high["excess"]],
               textposition="top center")])
card(2, "المواسم والمتوقع", "Seasonality",
     "نوفمبر أزحم شهر (1.47) ويوليو أهدى شهر (0.71)، و3 شهور فعاليات تجاوزت المتوقع.",
     [("الركاب الشهري", style(f_year, title="Monthly Metro Riders (Millions)")),
      ("المؤشر الموسمي", style(f_si, title="Seasonal Index 2025", yaxis_range=[0, 1.7])),
      ("الفعلي مقابل المتوقع", style(f_exp, title="Actual vs Expected Riders"))])

sc = pd.DataFrame({"type": ["Commuter", "Student", "Event Fan", "Tourist"],
                   "2025": [4.2, 4.1, 3.5, 3.2], "2026": [4.7, 4.2, 3.6, 3.3],
                   "r25": [520, 280, 130, 70], "r26": [210, 190, 330, 270]})
ov = [(sc["2025"] * sc["r25"]).sum() / sc["r25"].sum(), (sc["2026"] * sc["r26"]).sum() / sc["r26"].sum()]
xs = list(sc["type"]) + ["Overall"]
f_simp = go.Figure([go.Bar(x=xs, y=list(sc["2025"]) + [round(ov[0], 2)], name="2025", marker_color=TEAL,
                           text=list(sc["2025"]) + [round(ov[0], 2)], textposition="outside"),
                    go.Bar(x=xs, y=list(sc["2026"]) + [round(ov[1], 2)], name="2026", marker_color=PURPLE,
                           text=list(sc["2026"]) + [round(ov[1], 2)], textposition="outside")])
f_mix = go.Figure([go.Bar(x=sc["type"], y=sc["r25"], name="2025", marker_color=TEAL),
                   go.Bar(x=sc["type"], y=sc["r26"], name="2026", marker_color=PURPLE)])
card(2, "مفارقة سمبسون", "Simpson's Paradox",
     "كل فئة تحسّن رضاها، لكن الرضا الكلي نزل من 4.01 إلى 3.86 لأن تركيبة الركاب تغيّرت.",
     [("الرضا", style(f_simp, title="Satisfaction by Rider Type", yaxis_range=[0, 5.5])),
      ("السبب: تغيّر التركيبة", style(f_mix, title="Survey Respondents by Type"))])

# =====================================================================
# DAY 3 — Lab 1: chart makeover
# =====================================================================
st3 = ["KAFD", "King Fahd Sport City", "Qasr Al Hokm", "King Khalid Airport", "Al Nakheel Mall",
       "King Saud University", "National Museum", "Olaya", "Ministry of Education"]
rates3 = [3.6, 12.4, 7.9, 6.1, 4.8, 9.3, 3.1, 5.4, 2.7]
riders3 = [150000, 22000, 64000, 58000, 41000, 33000, 27000, 120000, 19000]
d3 = pd.DataFrame({"station": st3, "rate": rates3, "riders": riders3})
s3 = d3.sort_values("rate")
f_basic = go.Figure(go.Scatter(x=rates3, y=st3, mode="markers", marker=dict(size=13, color=TEAL)))
f_sorted = go.Figure(go.Scatter(x=s3["rate"], y=s3["station"], mode="markers+text", text=s3["rate"],
                                textposition="middle right", marker=dict(size=13, color=TEAL)))
f_lolli = go.Figure()
for _, r in s3.iterrows():
    f_lolli.add_trace(go.Scatter(x=[0, r["rate"]], y=[r["station"]] * 2, mode="lines",
                                 line=dict(color="#dcdcdc", width=2), showlegend=False, hoverinfo="skip"))
f_lolli.add_trace(go.Scatter(x=s3["rate"], y=s3["station"], mode="markers", showlegend=False,
                             marker=dict(size=s3["riders"] / 3500 + 8, color=TEAL, opacity=0.75),
                             customdata=s3["riders"],
                             hovertemplate="%{y}<br>Rate %{x}<br>Riders %{customdata:,}<extra></extra>"))
f_bars = go.Figure(go.Bar(x=s3["rate"], y=s3["station"], orientation="h", marker_color=TEAL,
                          text=s3["rate"], textposition="outside"))
card(3, "كيف تغيّر الرسمة القرار؟", "Chart Makeover",
     "نفس البيانات بأربع رسومات: الترتيب يكشف الأعلى، والحجم يضيف عدد الركاب، والأعمدة أسرع للمقارنة.",
     [("١ الأساسية", style(f_basic, height=460, left=175, title="Riyadh Metro - Complaint Rates")),
      ("٢ مرتبة", style(f_sorted, height=460, left=175, title="Sorted + clear title")),
      ("٣ طبقات", style(f_lolli, height=460, left=175, title="Bubble size = riders")),
      ("٤ أعمدة", style(f_bars, height=460, left=175, title="Bars"))])

# Day 3 — Lab 2: shared vs free scales
trips = pd.DataFrame({
    "Car": [2400, 2450, 2300, 2350, 2450, 2100, 1900, 1950, 2500, 2550, 2600, 2580],
    "Metro": [900, 950, 850, 920, 980, 880, 800, 820, 1000, 1050, 1080, 1060],
    "Bus": [420, 430, 400, 410, 440, 380, 350, 360, 450, 460, 470, 465],
    "Ride app": [520, 530, 580, 540, 550, 600, 640, 620, 540, 530, 550, 600],
    "Walking": [160, 170, 150, 140, 110, 70, 50, 55, 90, 130, 170, 180]}, index=months)
mode_cols = [TEAL, PURPLE, CRIMSON, GOLD, SLATE]
f_crowd = go.Figure([go.Scatter(x=months, y=trips[c], name=c, line=dict(color=col, width=3))
                     for c, col in zip(trips.columns, mode_cols)])
f_crowd.update_yaxes(rangemode="tozero")


def multiples(shared):
    f = make_subplots(rows=1, cols=5, subplot_titles=list(trips.columns), shared_yaxes=shared)
    for i, c in enumerate(trips.columns, 1):
        f.add_trace(go.Scatter(x=months, y=trips[c], mode="lines+markers", showlegend=False,
                               line=dict(color=TEAL, width=2.5)), row=1, col=i)
    f.update_yaxes(rangemode="tozero")
    if shared:
        f.update_yaxes(range=[0, 2800])
    f.update_xaxes(tickvals=["Jan", "Jun", "Dec"])
    return f


card(3, "مقياس موحّد أم مستقل؟", "Shared vs Free Scales",
     "الموحّد يكشف الأحجام (السيارة الأكبر)، والمستقل يكشف النمط (المشي ينهار في الصيف).",
     [("مزدحمة", style(f_crowd, title="Monthly trips by mode (thousands)")),
      ("مقياس موحّد", style(multiples(True), title="Shared Scales")),
      ("مقياس مستقل", style(multiples(False), title="Free Scales"))])

# Day 3 — Lab 3: honest charts
yrs = ["2024", "2025", "2026"]
sat = [3.92, 3.95, 3.88]
f_mis = go.Figure(go.Bar(x=yrs, y=sat, marker_color=CRIMSON, text=sat, textposition="outside"))
f_cor = go.Figure(go.Bar(x=yrs, y=sat, marker_color=TEAL, text=sat, textposition="outside"))
card(3, "المحور المضلّل", "Misleading Axis",
     "محور يبدأ من 3.8 يجعل فرق 0.07 يبان انهيار! ابدأ دائمًا من الصفر في الأعمدة.",
     [("مضلّلة", style(f_mis, title="Ride App Satisfaction (misleading)", yaxis_range=[3.8, 4.0])),
      ("مصحّحة", style(f_cor, title="Ride App Satisfaction (corrected)", yaxis_range=[0, 5]))])

car = [29500, 28400, 26900]
tot = list(pd.Series(car).cumsum())
f_tot = go.Figure(go.Scatter(x=yrs, y=tot, mode="lines+markers+text", text=[f"{v:,}" for v in tot],
                             textposition="top center", line=dict(color=TEAL, width=3)))
f_ann = go.Figure(go.Scatter(x=yrs, y=car, mode="lines+markers+text", text=[f"{v:,}" for v in car],
                             textposition="top center", line=dict(color=PURPLE, width=3)))
card(3, "المجموع التراكمي", "Running Total",
     "التراكمي دائمًا طالع، بينما مشاوير السيارة السنوية تنزل كل سنة.",
     [("تراكمي", style(f_tot, title="Car Trips - Running Total", yaxis_range=[0, max(tot) * 1.2])),
      ("سنوي", style(f_ann, title="Car Trips per Year", yaxis_range=[0, max(car) * 1.2]))])

tol = ["#4477AA", "#EE6677", "#228833", "#CCBB44", "#AA3377"]
symbols = ["circle", "square", "triangle-up", "diamond", "triangle-down"]
vals = [[2350, 2290, 2210], [40, 520, 760], [380, 400, 390], [480, 530, 570], [120, 125, 130]]
names = {"en": ["Car", "Metro", "Bus", "Ride App", "Walking"],
         "ar": ["سيارة", "مترو", "باص", "تطبيق توصيل", "مشي"]}


def bilingual(lang):
    f = go.Figure([go.Scatter(x=yrs, y=v, name=n, mode="lines+markers",
                              marker=dict(symbol=s, size=11, color=c), line=dict(color=c, width=3))
                   for v, n, s, c in zip(vals, names[lang], symbols, tol)])
    if lang == "ar":
        style(f, title="المشاوير اليومية حسب وسيلة النقل", yaxis=dict(side="right", title="بالآلاف"))
    else:
        style(f, title="Daily Trips by Transport Mode", yaxis_title="Thousands")
    return f


card(3, "ألوان للجميع وبلغتين", "Accessible & Bilingual",
     "ألوان آمنة لعمى الألوان + شكل مختلف لكل خط + لغة الجمهور. والمترو قفز بعد تشغيله في ديسمبر 2024.",
     [("English", bilingual("en")), ("عربي", bilingual("ar"))])

# =====================================================================
# HTML
# =====================================================================
TEMPLATE = Path(__file__).with_name("template.html").read_text(encoding="utf-8")
html = (TEMPLATE.replace("/*PLOTLY_JS*/", get_plotlyjs())
        .replace("/*CARDS_JSON*/", json.dumps(CARDS, ensure_ascii=False))
        .replace("{{ROWS}}", f"{len(md):,}"))
out = Path(__file__).resolve().parent.parent / "docs" / "index.html"
out.write_text(html, encoding="utf-8")
print("Saved", out, f"({out.stat().st_size / 1e6:.1f} MB)")
