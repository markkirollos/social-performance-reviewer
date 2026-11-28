<div dir="rtl">

# مراجع أداء السوشيال ميديا

**من ملف منشورات واحد… لتقرير يقولك إيه اللي شغال وإيه اللي لأ.**

الأداة بتاخد ملف CSV أو JSON فيه منشوراتك من إنستجرام أو فيسبوك أو تيك توك، وتطلعلك تقرير واضح في المتصفح:
معدل التفاعل لكل منشور، أحسن أيام وأوقات النشر، ميكس المحتوى، أقوى وأضعف ٥ منشورات، وتوصيات مكتوبة بالكلام العادي.

مفيش حساب، ومفيش رفع لأي بيانات: كل الحساب بيحصل جوه المتصفح على جهازك.

![الأداة مع تقرير جاهز](docs/screenshot-app.png)

## افتحها على جهازك (خطوة بخطوة)

### أسهل طريقة: من غير تنزيل خالص
افتح الرابط ده من الموبايل أو الكمبيوتر:
**https://markkirollos.github.io/social-performance-reviewer/**

### ويندوز
1. اضغط على الزرار الأخضر **Code** فوق، وبعدين **Download ZIP**.
2. فك ضغط الملف في أي مكان (الـ Desktop مثلاً).
3. دوس **دبل كليك** على `Start-Windows.bat`.
4. المتصفح هيفتح لوحده على الأداة. لو ظهرت رسالة "Windows protected your PC"، دوس **More info** وبعدين **Run anyway**.
5. اسحب ملف المنشورات على المربع، أو دوس عليه واختار الملف من جهازك.

![شاشة البداية](docs/app-start.png)

### ماك
1. نزّل الـ ZIP وفك ضغطه.
2. دبل كليك على `Start-Mac.command`.
3. لو ظهر "cannot be opened because it is from an unidentified developer": كليك يمين على الملف → **Open** → **Open**.
4. لو لسه مش فاتح، دبل كليك على `social-performance-reviewer.html` نفسه.

### على طول من غير أي زرار
دبل كليك على `social-performance-reviewer.html` بيفتح الأداة في المتصفح. مش محتاجة أي تثبيت ولا إنترنت.

## أعمل التصدير إزاي؟

- **فيسبوك (صفحة):** Meta Business Suite → Insights → Content، ومن هناك استخدم Export وتختار CSV. الملف بيرجّع صف لكل منشور.
- **إنستجرام:** مفيش تصدير رسمي بيطلّع كل منشور بأرقامه في ملف واحد، فأسهل طريق إنك تجمع الأرقام من Insights أو من Meta Business Suite → Content، أو من أي أداة تصدير بتستخدمها، وتحفظها CSV بالأعمدة اللي تحت.
- **تيك توك:** من TikTok Analytics → Content، أو من تصدير البيانات في حساب Business، وتختار آخر فترة.

الأداة بتتعرّف على الأعمدة لوحدها: التاريخ، النص، النوع، لايكات، كومنتات، شير، سيف، وصول، ظهور، مشاهدات، ولينك المنشور. الأسماء ممكن تكون عربي أو إنجليزي.

## التقرير بيوري إيه

| الجزء | إيه اللي فيه |
| --- | --- |
| الملخص | عدد المنشورات، متوسط معدل التفاعل، إجمالي التفاعل، متوسط الوصول، أحسن يوم وأحسن وقت |
| أفضل أيام النشر | متوسط معدل التفاعل لكل يوم في الأسبوع |
| أفضل أوقات النشر | متوسط التفاعل حسب وقت النشر (٣ ساعات لكل خانة) |
| ميكس المحتوى | كل نوع (ريلز/فيديو/كاروسيل/صورة) بعدد منشوراته ومتوسط تفاعله |
| معدل التفاعل لكل منشور | جدول كامل مرتب من الأعلى للأقل |
| أقوى وأضعف ٥ | عشان تشوف الفرق بين اللي شغال واللي لأ |
| التوصيات | ٣–٦ توصيات مبنية على أرقام الملف نفسه |
| ملاحظات البيانات | الأعمدة اللي اتقرأت، الصفوف اللي اتخطّت، وطريقة الحساب |

بعد ما التقرير يظهر، فيه زرارين: **حمّل التقرير كملف HTML** (ملف واحد تقدر تبعته لأي حد)، و**اطبع أو احفظ PDF**.

## حدود لازم تعرفها

- **معدل التفاعل** = (لايكات + كومنتات + شير + سيف) ÷ الوصول. لو الملف مفيهوش وصول كفاية، بيقسم على الظهور، وبعدها على المشاهدات (زي تيك توك)، وبعدها على عدد المتابعين اللي بتكتبه. التقرير بيقولك الأساس اللي استخدمه وكام منشور على كل أساس.
- **التواريخ:** لو الملف مكتوب بصيغة يوم/شهر، الأداة بتقراها كده. لو لقيت أرقام أكبر من ١٢ في خانة الشهر بتعرف إن الصيغة شهر/يوم. والتقرير بيوري الصيغة اللي استخدمها.
- **الأوقات:** المنشورات اللي مفيهاش وقت مش بتدخل في تحليل "أفضل وقت".
- **الأوقات زي ما هي في الملف**، من غير تحويل لمنطقة زمنية. لو التصدير بتاعك UTC، حوّله للتوقيت بتاعك قبل التحليل عشان نصيحة "أحسن وقت" تطلع صح.
- **التوصيات قواعد** مبنية على أرقام الملف، مش تحليل ذكاء اصطناعي، ومش بتعرف حاجات زي الميزانية أو الموسم أو الحملات المدفوعة.
- **مش بديل** عن Ads Manager ولا Insights بتاع المنصة، ومش بيقيس المبيعات.

## جرّب على بيانات تجريبية

- [تقرير جاهز من البيانات التجريبية](https://markkirollos.github.io/social-performance-reviewer/demo-report.html) — يفتح على طول في المتصفح، وفيه كمان نسخة في `demo/demo-report.html`.
- [ملف إنستجرام تجريبي](demo/sample-instagram.csv) · [ملف فيسبوك](demo/sample-facebook.json) · [ملف تيك توك](demo/sample-tiktok.csv)
- جوه الأداة نفسها فيه زرار **"جرّب على بيانات تجريبية"** بيشتغل من غير أي ملف.

## الملفات

```
social-performance-reviewer.html   الأداة كلها في ملف واحد
Start-Windows.bat                  تشغيل بضغطة على ويندوز
Start-Mac.command                  تشغيل بضغطة على ماك
demo/                              بيانات تجريبية + تقرير جاهز
docs/                              صور الشرح
tools/make_samples.py              السكريبت اللي عمل البيانات التجريبية
REVIEW.md                          ملاحظات مراجعة الكود قبل النشر
```

## الرخصة

MIT — التفاصيل في [LICENSE](LICENSE).

</div>

---

# Social Performance Reviewer

One post export in, one clear report out: engagement rate per post, best posting days and times, content mix, top and bottom performers, and plain-language recommendations.

Everything runs in your browser. No account, no upload, no internet connection needed.

![The tool with a finished report](docs/screenshot-app.png)

## Open it on your computer

**Easiest: nothing to download**
Open **https://markkirollos.github.io/social-performance-reviewer/** on your phone or computer.

**Windows**
1. Click the green **Code** button above, then **Download ZIP**.
2. Unzip it anywhere, for example on your Desktop.
3. Double-click `Start-Windows.bat`.
4. If Windows says "Windows protected your PC", click **More info**, then **Run anyway**.
5. Drag your export onto the box, or click it and pick the file.

**macOS**
1. Download and unzip the repo.
2. Double-click `Start-Mac.command`.
3. If macOS says it cannot be opened because it is from an unidentified developer: right-click the file, choose **Open**, then **Open** again.
4. If it still will not open, double-click `social-performance-reviewer.html` itself.

Double-clicking the `.html` file always works, on any computer, with nothing installed.

## Where the data comes from

- **Facebook Page:** Meta Business Suite, Insights, Content, then Export as CSV (one row per post).
- **Instagram:** there is no official export with per-post numbers in one file. Collect the numbers from Insights or Meta Business Suite, Content, or from whatever export tool you already use, and save them as CSV with the columns below.
- **TikTok:** TikTok Analytics, Content, or the data export in a Business account.

Column names are detected automatically, in English or Arabic: date, caption, media type, likes, comments, shares, saves, reach, impressions, views, post link.

## What the report shows

Summary cards, average engagement rate by weekday, by posting time, content mix by format, a full per-post table, top and bottom five posts, three to six recommendations built from this file's numbers, and data notes saying which columns were read and how the rate was calculated.

Two buttons finish the job: **Download report as HTML** (one file you can send to anyone) and **Print or save as PDF**.

## Limits

- **Engagement rate** = (likes + comments + shares + saves) / reach. Without enough reach it divides by impressions, then by views (as on TikTok), then by the follower count you type in. The report says which basis it used and how many posts used each.
- **Times are used exactly as written in the file**, with no timezone conversion. If your export is in UTC, convert it first or the "best time" advice will be off by your offset. Posts without a time are left out of the time analysis.
- **Dates:** day/month is the default for slashed dates; a value above 12 in either position settles the format. The report states which format it used.
- **Recommendations are rules** over this file's numbers, not a model's opinion. They do not know your budget, seasonality or paid campaigns.
- **Not a replacement** for Ads Manager or the platform's own Insights, and it does not measure sales.

## Files

```
social-performance-reviewer.html   the whole tool, one file
Start-Windows.bat                  one-click launcher for Windows
Start-Mac.command                  one-click launcher for macOS
demo/                              sample exports and a finished report
docs/                              screenshots used in this README
tools/make_samples.py              the script that generated the sample data
REVIEW.md                          what the pre-publish code review changed
```

## License

MIT. See [LICENSE](LICENSE).
