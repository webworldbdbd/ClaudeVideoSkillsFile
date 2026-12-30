# Image Generation Prompt

## ক্রম
1. বিষয় (Master Character Block)
2. কাজ ও অভিব্যক্তি
3. পরিবেশ
4. Shot size ও angle
5. Composition
6. আলো ও সময়
7. রং প্যালেট
8. Art style (প্রজেক্টে স্থির বাক্য)
9. Aspect ratio

## Style বাক্য
- 2D Cartoon: `flat 2D cartoon, thick clean outlines, solid colors, simple soft shadows, rounded shapes`
- Anime: `2D anime illustration, fine line art, two-tone cel shading, detailed expressive eyes, painted background`

## নিয়ম
- দেখা যায় এমন শব্দ লিখুন; "সুন্দর", "awesome" বাদ।
- এক prompt-এ এক মুহূর্ত; "তারপর" লিখবেন না।
- দুই ক্যারেক্টার থাকলে প্রত্যেকের অবস্থান ও রং আলাদা করে লিখুন, বৈশিষ্ট্য মিশে যাওয়া ঠেকাতে।
- ছবির ভেতরে বাংলা লেখা চাইবেন না; এডিটিং-এ বসান।
- negative prompt সুবিধা থাকলে আলাদা দিন; না থাকলে ইতিবাচকভাবে লিখুন ("plain empty wall")।
- টুলভেদে parameter বদলায়; অজানা flag বানাবেন না।

## ধরন
**Character sheet:** `character turnaround sheet, front, three-quarter, side and back views of the same character, neutral pose, plain white background, [block], [style]`
**Background plate:** `empty city rooftop, clay pots along the left edge, water tank at back right, no characters, [light], [style], 16:9`
**Thumbnail:** বড় মুখ, তীব্র অভিব্যক্তি, পটভূমির সাথে বিপরীত রং, লেখার জন্য ফাঁকা পাশ।

## সমস্যা সমাধান
| সমস্যা | সমাধান |
|---|---|
| চেহারা বদলায় | reference image দিন, block হুবহু রাখুন |
| বাড়তি হাত/আঙুল | pose সরল করুন, হাত ফ্রেমের বাইরে বা বস্তু ধরা অবস্থায় রাখুন |
| স্টাইল ভেসে যায় | style বাক্য স্থির রাখুন, পরস্পরবিরোধী শব্দ (realistic, 3D) বাদ দিন |
| বেশি ভিড় | পটভূমির বিবরণ কমান |
