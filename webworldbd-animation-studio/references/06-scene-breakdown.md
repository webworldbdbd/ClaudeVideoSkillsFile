# সিন ব্রেকডাউন ও Scene Output Format

## নিয়ম
- এক শটে এক প্রধান কাজ।
- জেনারেটরের ক্লিপ-সীমা অনুযায়ী শট ভাঙুন (সাধারণত কয়েক সেকেন্ড; ব্যবহৃত টুলে যাচাই করুন)।
- ID: S01-SH01।

## বাধ্যতামূলক Output Format (প্রতিটি সিনের জন্য)
```
### SCENE [নম্বর]: [শিরোনাম]
- সময়কাল:
- লোকেশন / সময় / আলো:
- ক্যারেক্টার (ID):
- গল্পে উদ্দেশ্য:
- Shot ও Angle:
- Action:
- সংলাপ / Voiceover:
- ক্যামেরা:
- Image Prompt (EN):
- Negative / Avoid:
- Video Prompt (EN):
- SFX / Ambience:
- Music:
- Transition:
- Continuity (শুরু অবস্থা → শেষ অবস্থা):
```
প্রযোজ্য নয় এমন ঘরে "নেই" লিখুন, ঘর বাদ দেবেন না।

## পূর্ণ উদাহরণ
### SCENE 01: শুকনো টব
- সময়কাল: ৫ সে.
- লোকেশন / সময় / আলো: ছাদ, বিকেল, বাঁ দিক থেকে উষ্ণ আলো
- ক্যারেক্টার: CH01
- উদ্দেশ্য: সমস্যা দেখানো
- Shot ও Angle: MS, eye level
- Action: টুনি ঝুঁকে পড়া পাতা আলতো করে তোলে; পাতা আবার পড়ে যায়
- সংলাপ: "আর একটু টিকে থাকো।"
- ক্যামেরা: ধীর push-in
- Image Prompt: `[CH01 block], leaning over a wilting plant in a clay pot on a city rooftop, medium shot, eye level, warm late-afternoon light from left, orange sky, flat 2D cartoon, clean shapes, 16:9`
- Negative: `text, watermark, extra arms, photorealism, second robot`
- Video Prompt: `The robot gently lifts one drooping leaf, lets go, the leaf falls back; its antenna sags. Slow push-in. Background stays still. 5 seconds.`
- SFX: বাতাস, পাতার খসখস
- Music: নরম, ধীর
- Transition: cut
- Continuity: টুনি টবের ডানে দাঁড়িয়ে → ডানে, অ্যান্টেনা ঝোলা

## শেষে Master তালিকা
| Shot ID | সময় | ক্যারেক্টার | লোকেশন | অবস্থা (বাকি/তৈরি/অনুমোদিত) |
|---|---|---|---|---|
