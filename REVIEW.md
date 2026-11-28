# Pre-publish code review · مراجعة قبل النشر

## بالعربي

قبل النشر، الملف `social-performance-reviewer.html` ونتيجته الفعلية على البيانات التجريبية اتعرضوا على **ChatGPT (النسخة المجانية)** وطلبنا منه مشاكل محددة بس، مش إعادة كتابة.
اتظبطت ٦ حاجات، وكلها اتجرّبت بعد التعديل على ٣ ملفات تجريبية (إنستجرام، فيسبوك، تيك توك) وملف فيه تواريخ بصيغة يوم/شهر ولينك مشبوه.

| # | اللي اتقال | اللي اتعمل |
| --- | --- | --- |
| 1 | تيك توك مش بيستخدم المشاهدات في حساب معدل التفاعل | اتضاف `views` كأساس للحساب، وبقى الأساس بيتختار حسب تغطية الملف: وصول ← ظهور ← مشاهدات ← متابعين |
| 2 | لو منشور واحد بس فيه وصول، الملف كله يتحوّل لحساب بالوصول وباقي المنشورات تختفي من المتوسطات | الأساس بقى بيتختار بتغطية ٦٠٪ على الأقل، وأي منشور ناقصه الرقم بياخد أقرب أساس متاح، والتقرير بيوري عدد المنشورات على كل أساس |
| 3 | التاريخ من غير وقت بيتحسب ١٢ بالليل، وممكن "أفضل وقت" يطلع نص الليل | بقى فيه `hasTime`، والمنشورات اللي مفيهاش وقت بتتستبعد من تحليل الأوقات، والتقرير بيقول كام منشور فيه وقت |
| 4 | تواريخ زي 04/05/2026 بتتقرا شهر/يوم غلط | بقى فيه كشف لصيغة التواريخ على مستوى الملف كله (يوم/شهر هو الافتراضي)، والتقرير بيوري الصيغة اللي استخدمها |
| 5 | التوصيات بتقدم حدود رقميّة كأنها معايير سوق | اتغيّر الكلام: التوصيات بقت "فرضيات تجربها" مش معايير ثابتة، واتشالت الجمل اللي بتدّعي إن الرد على الكومنتات "بيرفع التوزيع" |
| 6 | لينكات المنشورات المستوردة مش متأمّنة (ممكن `javascript:`) | اللينك بيتحوّل لرابط قابل للضغط بس لو `http` أو `https`، غير كده بيظهر كنص عادي |

اللي اتساب زي ما هو: التصميم، وقواعد التوصيات نفسها (بس بصياغة أهدى)، لأنها الجزء المفيد في الأداة.

## English

Before publishing, `social-performance-reviewer.html` and its real output on the sample data were put in front of **ChatGPT (free tier)** with one instruction: list concrete problems, no rewrite. Six findings came back and all six were fixed and re-tested against the three sample exports plus an edge-case file with day/month dates and a `javascript:` link.

| # | Finding | Change |
| --- | --- | --- |
| 1 | TikTok engagement rates ignored video views | `views` added as a basis; the basis is now picked by coverage: reach, then impressions, then views, then followers |
| 2 | One post with reach switched the whole file to reach and silently dropped the rest from averages | Basis now needs 60% coverage, each post falls back to the next available number, and the report lists how many posts used each basis |
| 3 | Dates without a time became midnight posts, which could make "best time" midnight | Posts carry `hasTime`; posts without a time are excluded from time analysis and the report shows how many had one |
| 4 | `04/05/2026` was read as month/day even in day-first exports | Date order is detected across the whole file (day/month is the default) and stated in the report |
| 5 | Recommendations presented numeric thresholds as market benchmarks | Wording changed to "things to test", and the claim that replying within an hour lifts distribution was removed |
| 6 | Imported post links were not checked for `javascript:` URLs | A link is clickable only when it is `http` or `https`; anything else renders as plain text |

Left as is: the layout, and the rule set behind the recommendations (softened wording only), since that is the useful part of the tool.
