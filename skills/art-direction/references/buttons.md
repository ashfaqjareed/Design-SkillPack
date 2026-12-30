# Buttons

Behaviour only. Colour, radius and type come from your tokens.

## Liquid button

A small pool rests in the button. It rises on hover, touch or keyboard focus and sloshes with the pointer. The motion is a damped wave, so no two hovers look the same. The loop stops when the surface settles.

Use it once per page, on the main action, when liquid means something to the subject: drinks, fuel, paint, water, cosmetics. On an accountant's site it is decoration, so choose another idea.

```html
<button class="liquid" type="button">Order for 10 people</button>
```

```css
.liquid{position:relative;isolation:isolate;overflow:hidden;min-height:52px;padding:0 28px;border:0;border-radius:var(--btn-radius);background:var(--btn-base);color:var(--btn-label);font:inherit;font-weight:650;cursor:pointer;touch-action:manipulation}
.liquid>svg{position:absolute;inset:0;width:100%;height:100%;z-index:-1;pointer-events:none;fill:var(--btn-fill)}
.liquid:active{transform:translateY(1px)}
.liquid:focus-visible{outline:3px solid currentColor;outline-offset:4px}
.liquid:disabled{opacity:.55;cursor:not-allowed}
```

```js
const calm = matchMedia('(prefers-reduced-motion: reduce)');

function liquidButton(btn, { rest = 0.2, full = 1.15 } = {}) {
  const N = 22, y = new Float32Array(N + 1), v = new Float32Array(N + 1);
  btn.insertAdjacentHTML('afterbegin', '<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path/></svg>');
  const path = btn.querySelector('svg path');

  let level = rest, speed = 0, target = rest, frame = 0, last = 0;

  const draw = () => {
    const at = i => 100 - level * 100 + y[i];
    let d = `M0 100L0 ${at(0)}`;
    for (let i = 0; i < N; i++) {
      const x = (i / N) * 100, next = ((i + 1) / N) * 100;
      d += `Q${x} ${at(i)} ${(x + next) / 2} ${(at(i) + at(i + 1)) / 2}`;
    }
    path.setAttribute('d', `${d}L100 ${at(N)}L100 100Z`);
  };

  const step = () => {
    speed = (speed + (target - level) * 0.03) * 0.84;
    level += speed;
    let energy = Math.abs(speed) * 100 + Math.abs(target - level) * 100;
    for (let i = 0; i <= N; i++) {
      const left = y[Math.max(i - 1, 0)], right = y[Math.min(i + 1, N)];
      v[i] = (v[i] - y[i] * 0.025 + (left + right - 2 * y[i]) * 0.22) * 0.955;
    }
    for (let i = 0; i <= N; i++) {
      y[i] = Math.max(-26, Math.min(26, y[i] + v[i]));
      energy += Math.abs(v[i]) + Math.abs(y[i]) * 0.1;
    }
    return energy;
  };

  const loop = now => {
    const steps = Math.min(4, Math.max(1, Math.round((now - last) / 16.7)));
    last = now;
    let energy = 0;
    for (let i = 0; i < steps; i++) energy = step();
    draw();
    frame = energy > 0.25 ? requestAnimationFrame(loop) : 0;
  };

  const wake = () => {
    if (calm.matches) { level = target; y.fill(0); v.fill(0); draw(); return; }
    if (!frame) { last = performance.now(); frame = requestAnimationFrame(loop); }
  };
  const splash = (event, force) => {
    const box = btn.getBoundingClientRect();
    const i = Math.round(((event.clientX - box.left) / box.width) * N);
    for (let j = -2; j <= 2; j++) if (i + j >= 0 && i + j <= N) v[i + j] += force / (1 + Math.abs(j));
  };
  const fill = () => { target = full; wake(); };
  const drain = () => { if (!btn.matches(':focus-visible')) { target = rest; wake(); } };

  btn.addEventListener('pointerenter', e => { splash(e, 7); fill(); });
  btn.addEventListener('pointermove', e => { splash(e, Math.max(-3, Math.min(3, e.movementX * 0.35))); wake(); });
  btn.addEventListener('pointerdown', e => { splash(e, 12); fill(); });
  btn.addEventListener('pointerleave', drain);
  btn.addEventListener('pointercancel', drain);
  btn.addEventListener('focus', () => { if (btn.matches(':focus-visible')) fill(); });
  btn.addEventListener('blur', () => { target = rest; wake(); });
  draw();
}

document.querySelectorAll('.liquid').forEach(btn => liquidButton(btn));
```

Set four tokens: --btn-base, --btn-fill, --btn-label, --btn-radius. The label sits on both base and fill, so it must pass 4.5 to 1 against both.

Tune: `rest` is the resting level, 0 for empty. `full` stays above 1 so the wave clears the top edge.

## Button that reports what happened

For anything that waits on a server. The button keeps its size, ignores a second click while busy, gives up after 10 seconds and tells screen readers the result.

```html
<button class="status" type="submit" data-state="idle">
  <span data-for="idle">Ask for a price</span>
  <span data-for="busy">Sending</span>
  <span data-for="done">We have your request</span>
  <span data-for="fail">Not sent. Try again</span>
</button>
<p class="visually-hidden" role="status"></p>
```

```css
.visually-hidden{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.status>span[data-for]{grid-area:1/1;opacity:0;visibility:hidden;transform:translateY(40%);transition:opacity .16s ease-out,transform .22s cubic-bezier(.2,.8,.2,1),visibility 0s .22s}
.status{display:inline-grid;place-items:center}
.status[data-state=idle]>[data-for=idle],.status[data-state=busy]>[data-for=busy],.status[data-state=done]>[data-for=done],.status[data-state=fail]>[data-for=fail]{opacity:1;visibility:visible;transform:none;transition-delay:0s}
@media(prefers-reduced-motion:reduce){.status>span[data-for]{transform:none;transition:none}}
```

```js
function statusButton(btn, live, action) {
  const set = state => {
    btn.dataset.state = state;
    btn.setAttribute('aria-disabled', String(state === 'busy'));
    live.textContent = state === 'idle' ? '' : btn.querySelector(`[data-for=${state}]`).textContent;
  };
  return async () => {
    if (btn.dataset.state === 'busy') return;
    set('busy');
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 10000);
    try { await action(controller.signal); set('done'); }
    catch { set('fail'); }
    finally { clearTimeout(timer); }
  };
}
```

```js
const run = statusButton(button, liveRegion, async signal => {
  const reply = await fetch('/api/quote', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(Object.fromEntries(new FormData(form))),
    signal,
  });
  if (!reply.ok) throw new Error('Request failed');
});
form.addEventListener('submit', event => {
  event.preventDefault();
  if (formIsValid()) run();
});
```

The busy guard only helps honest users. Block duplicates on the server too.
