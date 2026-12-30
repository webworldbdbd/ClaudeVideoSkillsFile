# WebWorldBD Animation Studio

2D Cartoon ও Anime ভিডিও প্রোডাকশনের Claude Skill (বাংলা)। Owner: **WebWorldBD** (webworldbd.com)।

## Structure
```
README.md
webworldbd-animation-studio/
├── SKILL.md
├── references/   (১৮টি module)
├── scripts/      (render.py, audio.py, vo_page.py)
└── assets/       (engine.html, sample-project.json)
```

## Installation
**Claude app / claude.ai**
1. `webworldbd-animation-studio.zip` নিন (অথবা ফোল্ডারটি ZIP করুন: `zip -r webworldbd-animation-studio.zip webworldbd-animation-studio/`)।
2. Customize → Skills (বা Plugins) পেজে Add → Upload skill দিয়ে আপলোড করে চালু করুন। Code execution চালু থাকতে হবে।

**Claude Code**
ফোল্ডারটি `~/.claude/skills/webworldbd-animation-studio/`-এ কপি করুন।

ZIP-এর ভেতরে সবার উপরে skill ফোল্ডারটি থাকতে হবে।

## Usage
- সম্পূর্ণ: "৬০ সেকেন্ডের ৯:১৬ cartoon বানাও, বিষয় পানি বাঁচানো।"
- একক module: "শুধু ক্যারেক্টার শিট দাও।" / "এই স্ক্রিপ্টের video prompt লেখো।" / "এই ভিডিওর QC চেকলিস্ট চালাও।"
- সরাসরি ডাকতে: "WebWorldBD Animation Studio skill ব্যবহার করো।"

**এক প্রম্পটে ভিডিও:** ইনস্টলের পর শুধু লিখুন, যেমন "পানি বাঁচানো নিয়ে একটা 2D কার্টুন ভিডিও বানাও"। না বললে 9:16 ধরে প্রশ্ন ছাড়াই বানাবে।

## Modules
গল্প, স্ক্রিপ্ট, ক্যারেক্টার, continuity, স্টোরিবোর্ড, সিন, image prompt, video prompt, ক্যামেরা, ভয়েস, সাউন্ড, মিউজিক, এডিটিং, ফাইনাল, QC, YouTube, মোশন গ্রাফিক্স, কোড রেন্ডার।

## সীমা
Code execution চালু থাকলে Skill কোড দিয়ে motion graphics ও flat 2D কার্টুন MP4 বানাতে পারে। হাতে-আঁকা মানের অ্যানিমে ছবি বা বাংলা কণ্ঠ নিজে তৈরি করে না। শুধু GitHub লিংক দিলে Skill ইনস্টল হয় না; ZIP আপলোড করুন।
