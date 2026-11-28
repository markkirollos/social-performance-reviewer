#!/usr/bin/env python3
"""Generate the sample exports shipped in demo/. Deterministic (fixed seed)."""
import csv, json, random, datetime as dt

random.seed(20261128)
FOLLOWERS = 24800
START = dt.date(2026, 9, 14)  # a Monday

captions_ar = [
    "٣ حاجات بنعملها قبل ما نطلق أي براند جديد",
    "الفرق بين الهوية البصرية واللوجو… في ٦٠ ثانية",
    "كام مرة قلت \"السوق واخد باله\"؟ خد بالك من التفاصيل دي",
    "سؤال: بتختاروا اسم البراند إزاي؟",
    "قبل وبعد: إعادة بناء هوية مطعم صغير",
    "٥ أخطاء بتقتل الكونتنت بتاعك",
    "إزاي نعمل خطة محتوى شهر في ساعتين",
    "الستوري اللي جاب لنا ٢٠ عميل في أسبوع",
    "مش كل ترند يستاهل تتنطط له",
    "من غير ما تصرف: ٣ طرق تزوّد الوصول",
    "الكلام اللي بيبيع مش دايماً الكلام الحلو",
    "وراء الكواليس: يوم تصوير كامل",
    "أهم رقم في التقرير بتاعك مش اللايكات",
    "براند صغير، ميزانية أصغر: نبدأ منين؟",
    "إمتى تقول لأ للعميل؟",
    "تجربة: غيّرنا أول ٣ ثواني في الفيديوهات",
]
captions_en = [
    "Three things we do before launching any brand",
    "Brand identity vs a logo, in 60 seconds",
    "Client win: 3 weeks from brief to launch",
    "Poll: how do you pick a brand name?",
    "Before / after: a small restaurant rebrand",
    "Five things that quietly kill your content",
    "How to build a month of content in two hours",
    "The story that brought 20 leads in one week",
    "Not every trend is worth chasing",
    "Three ways to grow reach without ad spend",
    "Behind the scenes: a full shoot day",
    "The most important number is not likes",
    "Small brand, smaller budget: where to start?",
    "When to say no to a client",
]

formats = {
    "reel":     dict(days=[1, 3], hours=[19, 20, 21], base_reach=(9000, 26000), eng=(0.055, 0.105), save=(0.06, 0.14), share=(0.05, 0.12)),
    "carousel": dict(days=[5], hours=[11, 12, 13], base_reach=(2500, 7000), eng=(0.035, 0.070), save=(0.14, 0.26), share=(0.03, 0.07)),
    "photo":    dict(days=[6], hours=[9, 10, 17], base_reach=(1500, 4500), eng=(0.018, 0.040), save=(0.02, 0.06), share=(0.01, 0.03)),
}

rows = []
day = START
n = 0
while len(rows) < 40:
    wd = day.weekday()  # Mon=0
    for fmt, cfg in formats.items():
        if wd in cfg["days"] and len(rows) < 40:
            hour = random.choice(cfg["hours"])
            reach = random.randint(*cfg["base_reach"])
            er = random.uniform(*cfg["eng"])
            eng = int(reach * er)
            saves = int(eng * random.uniform(*cfg["save"]))
            shares = int(eng * random.uniform(*cfg["share"]))
            comments = max(2, int(eng * random.uniform(0.03, 0.09)))
            likes = max(5, eng - saves - shares - comments)
            cap = random.choice(captions_ar) if n % 3 else random.choice(captions_en)
            rows.append({
                "Post date": dt.datetime.combine(day, dt.time(hour, random.choice([0, 15, 30, 45]))).strftime("%Y-%m-%d %H:%M:%S"),
                "Caption": cap,
                "Media type": fmt,
                "Likes": likes,
                "Comments": comments,
                "Shares": shares,
                "Saves": saves,
                "Reach": reach,
                "Impressions": int(reach * random.uniform(1.15, 1.6)),
                "Permalink": f"https://www.instagram.com/p/DEMO{n:03d}/",
            })
            n += 1
    day += dt.timedelta(days=1)

rows.sort(key=lambda r: r["Post date"])
with open("/downloads/spr/demo/sample-instagram.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)

# --- Facebook page export (JSON) ---
fb = []
for i, r in enumerate(rows[:28]):
    fb.append({
        "created_time": r["Post date"].replace(" ", "T") + "+0000",
        "message": r["Caption"],
        "type": {"reel": "video", "carousel": "photo", "photo": "photo"}[r["Media type"]],
        "likes": int(r["Likes"] * random.uniform(0.8, 1.6)),
        "comments": int(r["Comments"] * random.uniform(0.7, 1.5)),
        "shares": int(r["Shares"] * random.uniform(0.5, 2.0)),
        "impressions": int(r["Impressions"] * random.uniform(0.7, 1.3)),
        "permalink_url": r["Permalink"].replace("instagram.com", "facebook.com"),
    })
json.dump({"data": fb}, open("/downloads/spr/demo/sample-facebook.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)

# --- TikTok export (CSV) ---
tk = []
for i, r in enumerate(rows[:24]):
    views = int(r["Reach"] * random.uniform(3, 9))
    tk.append({
        "Date": r["Post date"].split(" ")[0],
        "Video title": r["Caption"],
        "Video views": views,
        "Likes": int(views * random.uniform(0.03, 0.09)),
        "Comments": max(1, int(views * random.uniform(0.002, 0.006))),
        "Shares": max(1, int(views * random.uniform(0.004, 0.012))),
        "Saves": max(1, int(views * random.uniform(0.003, 0.010))),
    })
with open("/downloads/spr/demo/sample-tiktok.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(tk[0].keys()))
    w.writeheader(); w.writerows(tk)

print("instagram rows:", len(rows), "| facebook rows:", len(fb), "| tiktok rows:", len(tk))
