# Posters

Pictures to present Galette, its plugins and its mobile application, in French and English, for social networks (`portrait`, 1080×1350) and link previews (`landscape`, 1200×630).

They are released under the terms of the CC-BY-SA license, like the 2016 poster. Fonts in `fonts/` keep their own licenses: PT Sans and Lato (SIL OFL), Font Awesome icons (SIL OFL).

## Render

```sh
python3 render.py            # everything
python3 render.py mobile     # one subject
```

It needs Chromium and Pillow, and writes `output/<subject>-<format>-<language>[-soon].png`. Each picture is checked: `ok`, or the list of what overflows or overlaps.

## Files

- `texts.json`: texts of each subject and language, with the alternative text (`alt`) to publish along with the picture. A subject with a `soon` text is also rendered with that label.
- `<subject>.html`: composition of a subject; `{{name}}` is replaced with its text.
- `poster.css`: layout, colours, laptop.
- `images/`: screenshots of the mobile application.

## Add a subject

1. Copy `objectslend.html`, and redraw the screen inside `.window`.
2. Add its texts to `texts.json`.
3. Run `render.py` with its name, and look at every picture.

For a plugin that is not maintained by the Galette team, name its author, tell it is a third party plugin, and get the author's agreement before publishing.

## Keep up to date

- Dates and remaining days in `galette` texts are computed for 2026-12-19.
- `mobile` uses real screenshots, in English, of the application under development: replace them once it is released.
