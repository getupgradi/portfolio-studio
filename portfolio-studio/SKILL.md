---
name: portfolio-studio
description: Turns a CV, a LinkedIn or Instagram bio, or a few lines about someone into a finished one-page personal website (a single HTML file) designed around their job, in Arabic, Darija, French or English, ready to publish for free. Use whenever someone wants a portfolio, personal site, online CV, "site perso", or a link to send to clients and recruiters, has school projects and is looking for an internship (stage, PFE, PFA), says "make a site from my CV", "dir lia site mn CV dyali", "sawb lia portfolio", "قاد ليا سيت من السيفي", or shares a CV and asks how to stand out, even if they never say "portfolio".
---

# Portfolio Studio

A recruiter or client gives a link a few seconds. The page has to answer three things at once: who this is, what they can do for me, and how to reach them. A CV pasted into a web template answers none of them.

Output: one `index.html` that opens with a double click.

## 1. Read the CV and sort the facts

Accept a PDF, a photo, a document, or plain text. Before designing, sort what you found:

- **Keep**: name, job, skills, projects, experience, studies, languages, email, professional links.
- **Leave off the page and tell them**: home address, birth date, ID number, marital status, children, and references' contact details. Many CVs carry these, but a public page is copied by strangers and bots.
- **Phone / WhatsApp**: include it only if they asked for it, or if clients book them by phone (trades, repairs). Otherwise use email and say why.
- **Missing**: list what would make the page stronger (a photo, a link to one project). Do not fill it yourself.

Never invent a client, number, rating, testimonial, year or skill level. No "5+ years" unless the CV says it, and no skill bars with percentages: nobody measured them. A short true page beats a full false one, because the first interview question exposes it.

If the job or the name is missing, ask one question. Otherwise start.

## 2. Decide the angle

Write one sentence for yourself: "Someone who needs ___ should contact them because ___." Take the reason from the strongest fact in the CV. That sentence becomes the headline, in the person's own register. Avoid headlines that fit anybody ("Passionate about excellence").

Darija means spoken Moroccan, not formal Arabic with a few Darija words: write هضر معايا, كوموندي, لادريسة, not التواصل, اطلب, العنوان. Read each line aloud as if saying it to a friend.

Students are the most common case. School projects are their experience, so projects come first: for each one, what it does, what they did in it, the tools, and a link or picture if they have one. Say which internship they want, how long and from when, on the first screen. Never open with an apology for missing experience.

## 3. Design for this job

The page should be recognisable as theirs with the name covered. Pick these from their world, not from habit:

- **Palette**: one background, one text color, one accent, taken from something in the job (copper wire, blueprint blue, lab glass). Purple gradients on dark, and cream with a serif and terracotta, are what every generated site looks like, so use them only if the job truly points there.
- **Type**: one display face with character and one quiet text face. Google Fonts are fine, with a system fallback. For Arabic use a real Arabic face (Alexandria, Reem Kufi, El Messiri, IBM Plex Sans Arabic, Tajawal).
- **One signature element**: a single interactive or moving thing that shows the job. An electrical engineering student's switch that lights the page, a developer's projects as stops on a bus line, an architecture student's floor plan where each room is a project. Draw it with CSS or inline SVG. Keep everything around it calm.

Sections: opening, work, experience, contact, plus skills and studies where they help. Drop a section that has nothing real in it. Use layout to separate things before reaching for cards.

## 4. Build it

- One file, CSS and JS inline. Nothing external except Google Fonts. Images only if the user gave them, embedded as data URIs.
- Set `lang`, and `dir="rtl"` for Arabic and Darija in Arabic letters. Use logical properties (`margin-inline-start`), and wrap emails, phones and Latin names in `<bdi>`.
- Must work at 360 px wide with no sideways scroll. Most people open it from a phone. Cap full-height sections (`min(92vh, 820px)`).
- In French, put a non-breaking space before `?`, `!` and `:`.
- Real links: `mailto:`, `tel:`, `https://wa.me/`. Contact reachable from the first screen.
- Content visible without JavaScript, visible keyboard focus, `prefers-reduced-motion` respected.
- A `<title>` with name and job, a meta description, and Open Graph title and description, so the link looks right in WhatsApp.

## 5. Check it

With access to a computer, save the CV text as `cv.txt` and run:

```
python scripts/check.py index.html --cv cv.txt --shots shots
```

It reports numbers and contacts that are on the page but not in the CV, private details, leftover placeholders, outside files and sideways overflow on a phone, and takes phone and desktop screenshots. Open the screenshots and look: cut text, overlaps, empty areas, weak contrast. Fix and run again. A warning about a number can be fine (a copyright year); decide, don't ignore.

With no computer access, go through the same list by reading the page, and say the screenshots were not taken.

## 6. Hand over

Keep it short, in the user's language:

1. The file.
2. What you left off for privacy, and what they could add.
3. How to put it online free: drag the folder with `index.html` to app.netlify.com/drop, or put it in a GitHub repository and turn on Pages. They create the account themselves.

Do not promise that the page will bring a job or clients.
