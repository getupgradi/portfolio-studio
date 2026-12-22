# 🌐 Portfolio Studio

[English](#english) · [الدارجة](#الدارجة)

<a name="english"></a>

**Give Claude your CV. Get a one-page personal website designed around what you study or do.**

Made first for students looking for an internship: school projects come before everything else.

One HTML file, in Arabic, Darija, French or English. No code to write, no template to fill in.

<p align="center"><img src="images/electrical-engineering.png" width="220"> <img src="images/student.png" width="220"> <img src="images/architecture.png" width="220"></p>

The three sites come from three fictional CVs, all in [`examples`](examples) with the CV each one started from. Download a folder and open `index.html` to try the light switch, the bus line and the floor plan.

## What it does

- Puts your projects first, and picks colors, type and one interactive element from your field.
- Leaves your home address, birth date, ID number and marital status off the page, and tells you.
- Is told never to add a client, number or skill that is not in your CV. A script compares the numbers and contacts on the page with the CV.
- Checks that the page fits a phone screen.

## Install

**claude.ai**: download `portfolio-studio.zip` from [Telegram](https://t.me/getupgradi), then Settings → Capabilities → Skills → Upload, from a computer browser.

**Claude Code**: copy the `portfolio-studio` folder into `~/.claude/skills/` (Windows: `C:\Users\YOU\.claude\skills\`).

Then give Claude your CV and say: *"Make a site from my CV."*

## Limits

- The check script needs Python 3.8+ and Chrome or Edge. Without them Claude goes through the same list by reading.
- Tested on three sample CVs with Claude Opus 5.6 in Claude Code on Windows. Not tested yet on Mac, Linux or inside claude.ai.
- You publish the page yourself. Netlify Drop and GitHub Pages both have a free option.
- Read the page before you publish it. It carries your name.

<a name="الدارجة"></a>

## الدارجة

**عطي السيفي ديالك لـ Claude، وكيعطيك سيت ديالك نتا، فيه البروجيات ديالك.**

مقادة قبل كلشي للطلبة اللي كيقلبو على ستاج.

- الألوان والديزاين كيجيو من داكشي اللي كتقرا ولا كتخدم.
- كتحيد لادريسة، لاكارط، نهار تزاديتي وواش مزوج، وكتقولها ليك.
- ما كتزيد حتى كليان ولا رقم ولا حاجة ما كايناش فالسيفي.
- فايل واحد، خدام فالتيليفون وفالبيسي.

**كيفاش تخدم بيها**

1. تيليشارجي `portfolio-studio.zip` من [التيليغرام](https://t.me/getupgradi).
2. دخل لـ Claude من البيسي: Settings ← Capabilities ← Skills ← Upload.
3. حط السيفي ديالك وقول: "قاد ليا سيت من هاد السيفي".

قرا السيت قبل ما تحطو فالنت، حيت فيه سميتك.

---

Made by [@getupgradi](https://instagram.com/getupgradi) · Telegram: [t.me/getupgradi](https://t.me/getupgradi)

License: MIT.
