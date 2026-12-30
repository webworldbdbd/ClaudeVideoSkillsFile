# কোড দিয়ে ভিডিও রেন্ডার

## প্রয়োজন
Python, Playwright (Chromium), ffmpeg, numpy। শুরুতে যাচাই করুন; কিছু না থাকলে যা আছে তা দিয়ে কাজ করুন ও কী বাদ গেল জানান। বাংলা ফন্ট: `fc-list :lang=bn`।

## পদ্ধতি
`assets/engine.html`-এ একটি global `render(t)`; প্রতিটি frame সময় t থেকে আঁকা হয় (CSS animation বা timer নয়, তাই ফল প্রতিবার একই)।

## ধাপ
skill ফোল্ডার read-only হতে পারে, তাই কাজের আলাদা ফোল্ডারে `assets/sample-project.json` কপি করে বদলান। লোগো ও ছবি project.json-এর পাশে রাখুন।
```
python3 SKILL_DIR/scripts/render.py project.json --stills 1,4,8
python3 SKILL_DIR/scripts/render.py project.json --out video.mp4
python3 SKILL_DIR/scripts/audio.py project.json video.mp4 --out final.mp4
python3 SKILL_DIR/scripts/audio.py project.json video.mp4 --voice voice.mp3 --out final.mp4
python3 SKILL_DIR/scripts/vo_page.py project.json
```
`SKILL_DIR` হলো এই skill-এর ফোল্ডার।

## project.json
| key | অর্থ |
|---|---|
| size, fps | যেমন [1080,1920], 30 |
| colors | bg1, bg2, accent, text |
| logo | ব্যাজের লোগো ফাইল; badge:false দিলে ব্যাজ নেই |
| scenes[].duration | সেকেন্ড |
| title, items | শিরোনাম ও কার্ড (সর্বোচ্চ ৪টি) |
| image | লোগো, screenshot বা আঁকা ছবি |
| character, wave | কার্টুন ক্যারেক্টার ও হাত নাড়া |
| talk | দৃশ্যের শুরু থেকে কথা বলার সময় [[শুরু, শেষ]] |
| vo | VO স্ক্রিপ্টের লাইন |

## এটি শুরুর ভিত্তি
প্রতিটি কাজে `engine.html` কাজের ফোল্ডারে কপি করে (render.py-তে `--engine engine.html` দিন) বিষয় অনুযায়ী নতুন layout, ক্যারেক্টার, পটভূমি, চার্ট ও transition যোগ করুন; সব ভিডিও একই রকম দেখালে চলবে না। নতুন কিছুও `render(t)`-এর ভেতরে চালান। লম্বা ভিডিও ভাগে ভাগে রেন্ডার করে concat করুন।

## ভয়েস sync
ভয়েস শোনা না গেলে `ffmpeg -i voice.mp3 -af silencedetect=n=-32dB:d=0.3 -f null -` দিয়ে বিরতি ধরে দৃশ্যের duration ও talk ঠিক করুন; অনুমান করা অংশ জানান। একাধিক ক্লিপ আগে concat করুন। ভয়েস ভিডিওর চেয়ে লম্বা হলে duration বাড়ান।

## Reference ভিডিও
ffprobe ও contact sheet দিয়ে ক্রম ও সময় বুঝুন; ভাবনা নিন, ডিজাইন নতুন করুন (হুবহু চাইলে অনুমতির কথা মনে করান)।

## ডেলিভারির আগে
ffprobe-এ duration, size; ফাইল 30 MiB-এর নিচে (বেশি হলে crf বাড়ান)। frame দেখে বানান ও overlap যাচাই।

## সীমা
ইঞ্জিনের 2D ক্যারেক্টার flat vector ধরনের। হাতে-আঁকা মানের অ্যানিমের জন্য আলাদা আঁকা ছবি লাগে (`image` দিয়ে বসান)। বাংলা কণ্ঠ এই স্ক্রিপ্টগুলো বানায় না।
