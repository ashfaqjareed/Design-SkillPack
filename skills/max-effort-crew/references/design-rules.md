# Design rules

Use for websites, apps, UI, posters, motion, and video.
Building a website or app screen? If the art-direction skill is installed, let it lead the look and use this file as a checklist.

## Start
1. One clear concept. One palette. Say both in one line each before building.
2. Check the user's brand first (colors, logo, type). Use it. If none exists, propose one and say so.
3. Real hierarchy, real content. No lorem ipsum, no fake numbers, no fake reviews.
4. Study references the user provides before inventing. Take the idea, not the exact work.

## Craft
- Type: pick a distinct, fitting pair. Do not default to the same font everywhere. Set a real scale and line height.
- Spacing: use a rhythm scale, not one value everywhere. Align optically.
- Color: a main surface, a secondary, and one accent. Check contrast (at least 4.5 to 1 for body text).
- Layout: use asymmetry and clear focal points. Do not center everything.
- Components: if you use a library (shadcn, Radix, Headless, and similar), restyle it. Never ship the default look.
- Icons: SVG only. No emoji in UI or code.
- Buttons: a primary and a secondary action. Verb-first labels.
- Copy: say what it does, plainly. No hype words.

## Never
1. Purple gradient.
2. Gradient text.
3. Glow effects.
4. Glossy blobs.
5. Emoji in navigation or UI.
6. A pill badge above the headline.
7. Vague copy.
8. Hype words.
9. Everything centered.
10. One lonely call to action.
11. Fake reviews or numbers.
12. One spacing value for everything.
13. Pill corners on everything.
14. Stat banners as filler.
15. Tiny all-caps labels.
16. Icon-in-box grids.
17. Cards that say nothing.
18. Bouncing animation.
19. Choppy motion.

## Motion
- Every interactive element: hover, press, focus, and a real transition.
- Animate transform and opacity only. Target 60 frames per second.
- Durations: short for feedback, longer for page changes. Use ease-out for entering and leaving, and make leaving faster. Ease-in feels slow because it starts late.
- Respect the reduced-motion setting: swap movement for a fade or no animation. Then look at the page in that mode, because overlapping text often hides there.
- Scroll effects must not hijack scrolling or hurt reading.

## Poster and print
- Set size, bleed, and safe margin first. Use 300 dpi for print.
- One focal point. Two type families at most. Strong contrast.
- Text must be exact. Check spelling twice.
- Keep text away from trim edges.

## Video and motion graphics
- Storyboard first: a list of scenes with the purpose of each.
- Hook in the first 3 seconds. One idea per scene.
- Captions for anything with speech. Check readability on a phone.
- Check audio levels and music rights.
- Export at the platform's native ratio.

## Using references (Pinterest, Behance, Dribbble, screenshots)
- Use only images and links the user gives you, or public pages you can read normally.
- Do not scrape or bulk download. Do not bypass logins or limits.
- Do not copy another artist's work. Describe what you learned (palette, spacing, mood) and make something new.
- Do not re-host other people's images in your output or in a public repo. Link to them instead.
- For Pinterest, use its official developer API only if the user has access, and follow its current terms.

## Accessibility and performance
- Keyboard reachable, visible focus, labels on every input, alt text on meaningful images.
- Works from 375 px wide up. Tap targets large enough.
- Compress images, lazy-load below the fold, avoid layout shift.
