# Menu and forms

## Phone menu

The browser's dialog element traps focus, closes with Escape and returns focus to the button, so none of that is written by hand.

```html
<button class="open" type="button" aria-expanded="false" aria-haspopup="dialog">Menu</button>
<dialog class="menu" aria-label="Menu">
  <button type="button" data-close>Close</button>
  <a href="#work">Work</a>
  <a href="#contact">Contact</a>
</dialog>
```

```css
.menu{width:100%;max-width:none;height:100dvh;max-height:none;margin:0;border:0;padding:max(20px,env(safe-area-inset-top)) 20px 24px;background:var(--menu-surface);color:var(--menu-ink);transform:translateY(-100%);transition:transform .38s cubic-bezier(.2,.8,.2,1),overlay .38s allow-discrete,display .38s allow-discrete}
.menu[open]{transform:none}
@starting-style{.menu[open]{transform:translateY(-100%)}}
@media(prefers-reduced-motion:reduce){.menu{transition:none}}
```

```js
function sheetMenu(dialog, opener) {
  opener.addEventListener('click', () => { dialog.showModal(); opener.setAttribute('aria-expanded', 'true'); });
  dialog.addEventListener('click', event => { if (event.target.closest('a,[data-close]')) dialog.close(); });
  dialog.addEventListener('close', () => { opener.setAttribute('aria-expanded', 'false'); });
}
```

On wide screens show the links. Do not hide five links behind a button when there is room.

## Form errors

- A real label above every field. A placeholder is not a label.
- Check when the person sends, then clear each error once it is fixed.
- Say what to type, with an example: "Use 9 to 16 digits, for example 077 123 4567."
- Link the message to the field with aria-describedby, set aria-invalid, and move focus to the first problem.
- Never clear what they typed.
- Set autocomplete and inputmode so phones help.
- Ask for the fewest fields that do the job.

Browser checks are for comfort. The server repeats every one of them.
