# Translations

One JSON file per language, flat keys, identical to `en.json`:

| File | Language |
|---|---|
| `en.json` | English (reference, fallback) |
| `de.json` | Deutsch |
| `es.json` | Español |
| `it.json` | Italiano |

The language comes from the Home Assistant profile (`hass.language`, first two letters). If a key is missing in a language, the English text is used.

Key groups: `el.*` element names, `sec.*` editor sections, `f.*` / `s.*` / `b.*` / `a.*` field labels, `h.*` helper texts, `vis.* disp.* mode.* src.* sort.* trig.* effect.* show.* align.* row.*` select options, `ed.*` editor texts, `rt.* ago.* dlg.* word.*` card and dialog texts, `card.desc` card picker description.

Placeholders: `{n}`, `{ago}`. Do not translate placeholders. In `ed.order_hint` and `h.alarm_text` the words in braces such as `{value}` are technical names and stay as they are.

The files are embedded into `roompilot-card.js` by `python tools/build.py`.
