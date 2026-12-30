# Hero and scroll

## Hero size

Limit the headline by width and height, or the main action drops off short laptop screens.

```css
.hero h1{font-size:clamp(3rem,min(17vw,25svh),18rem)}
```

Set the width share from the longest real word, not from a sample.

## Opening image

A framed image opens to the full width as it enters. Uses the browser's own scroll timeline, so there is no script. Browsers without support show the image open.

```css
.aperture{clip-path:inset(var(--open-y,14%) var(--open-x,20%) round var(--open-r,28px))}
@supports(animation-timeline:view()){
  .aperture{animation:open linear both;animation-timeline:view();animation-range:entry 20% cover 45%}
  @keyframes open{to{clip-path:inset(0 0 round 0)}}
}
@supports not (animation-timeline:view()){.aperture{clip-path:none}}
@media(prefers-reduced-motion:reduce){.aperture{animation:none;clip-path:none}}
```

Use it for a photo that rewards size. A weak photo gets weaker.

## Pinned scroll story

One object changes while the page scrolls. Works in both directions and never takes over the scroll. Without JavaScript, or with reduced motion, the section stays a normal block with all steps visible.

```html
<section class="stage" aria-label="How it is made">
  <div class="pin">
    <svg role="img" aria-label="Describe the object"></svg>
    <ol class="beats"><li>Step</li><li>Step</li><li>Step</li></ol>
  </div>
</section>
```

```css
.stage.live{height:var(--stage-length,320vh)}
.stage.live>.pin{position:sticky;top:0;height:100svh;overflow:clip}
```

```js
function scrollStage(section, render) {
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let near = false, queued = false;
  const update = () => {
    queued = false;
    section.classList.toggle('live', !reduced.matches);
    if (reduced.matches) return render(1, true);
    const box = section.getBoundingClientRect();
    const travel = Math.max(1, box.height - innerHeight);
    render(Math.min(1, Math.max(0, -box.top / travel)), false);
  };
  const ask = () => { if (!queued) { queued = true; requestAnimationFrame(update); } };
  new IntersectionObserver(([entry]) => { near = entry.isIntersecting; ask(); }).observe(section);
  addEventListener('scroll', () => near && ask(), { passive: true });
  addEventListener('resize', ask);
  reduced.addEventListener('change', ask);
  update();
}
```

```js
const between = (from, to, p) => {
  const t = Math.min(1, Math.max(0, (p - from) / (to - from)));
  return t * t * (3 - 2 * t);
};
scrollStage(document.querySelector('.stage'), (progress, still) => {
  object.style.opacity = still ? 1 : between(0.1, 0.3, progress);
});
```

Write the plain layout first. Put every overlapping or hidden style under `.live`, for example `.live .beats li`. If you style the steps outside `.live`, they will stack on top of each other for people with reduced motion.

Rules: three steps at most, 300 to 350vh, and each step gets a stretch where nothing moves so it can be read. When `still` is true, draw the most useful single picture, not the last frame.

## Headline reveal

One or two headlines per page. Text is visible until the script runs, so a failed script hides nothing.

```html
<h2><span class="rise">Feeding a</span> <span class="rise" style="--i:1">whole office?</span></h2>
```

```css
.rise{display:block}
.js .rise{clip-path:inset(0 0 100% 0);transform:translateY(.35em)}
.js .rise.seen{clip-path:inset(-20% -5% -20% -5%);transform:none;transition:clip-path .7s cubic-bezier(.2,.8,.2,1),transform .7s cubic-bezier(.2,.8,.2,1);transition-delay:calc(var(--i,0)*70ms)}
@media(prefers-reduced-motion:reduce){.js .rise{clip-path:none;transform:none;transition:none}}
```

```js
function revealOnce(items) {
  if (!('IntersectionObserver' in window)) return;
  document.documentElement.classList.add('js');
  const seen = new IntersectionObserver(entries => entries.forEach(entry => {
    if (entry.isIntersecting) { entry.target.classList.add('seen'); seen.unobserve(entry.target); }
  }), { threshold: 0 });
  items.forEach(item => seen.observe(item));
}

revealOnce(document.querySelectorAll('.rise'));
```

Reveal whole lines, not letters. Split letters break screen readers and joined scripts such as Sinhala, Tamil and Arabic.
