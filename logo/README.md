# Galette Logo

This is the main project logo. This is released under the terms of the GPLv3 license (see LICENSE file)

`galette_croquee.svg` is the biscuit eaten step by step, down to the crumbs; the crumbs are on the [API documentation](https://apidoc.galette.eu).

The `plugins` directory contains a logo for each plugin, all drawn around the Galette biscuit; they are released under the same terms. HelloAsso and Stripe ones are original drawings, not the logos of those companies.

The `bots` directory contains the avatars of the GitHub bots of the project, drawn around the biscuit in the same way; they are released under the same terms. The PNG files are the ones used on GitHub, their background is `#ffe9bd`.

The `icons` directory contains the icons of the [website](https://galette.eu), of the [manual](https://doc.galette.eu), of the [API documentation](https://apidoc.galette.eu), of the [telemetry](https://telemetry.galette.eu) and of the themes of Galette (`theme-*`), and those drawn for its dashboard, its messages and its features, drawn around the biscuit in the same way; they are released under the same terms.

The `headers` directory contains the drawings proposed for the big headers of the [telemetry](https://telemetry.galette.eu), drawn in the same way. The dish and the map were chosen; the slices, the stacks and the oven are kept for later. Figures are those of December 2026. They are released under the same terms, except borders of the map, which come from [mledoze/countries](https://github.com/mledoze/countries) (ODbL).

The `favicons` directory contains the same drawings with fewer and thicker lines, to be read at 16 pixels; they are released under the same terms. A light outline keeps them visible on dark tabs. The telemetry uses `dish`, and `gauge-light` for its administration. `legalnotices` and `objectslend` are new drawings; `registration` is for the registration of an association on the dashboard of Galette; files with a suffix (`legalnotices-document`, `objectslend-arrows`...) are the other proposals for them. The other directories are proposals that were not kept: no outline (`plain`), on a yellow square (`yellow`), on a black square (`dark`).

## Drawing guidelines

- Everything is drawn around the biscuit of the logo. It plays a part in the object (a wheel, a head, a dial, a stamp), it is not a decoration. It is always whole and round, unless being broken or eaten is the subject.
- One to three ideas per drawing, depending on the subject (a map and a pin; a box, arrows and the biscuit), that can be recognized without any text. Never the logo of a company.
- Large drawings (`icons`, `plugins`): `viewBox="0 0 128 128"`, black lines, 4 wide, round caps and joins. Use them from 40 pixels.
- Small drawings (`favicons`): `viewBox="0 0 32 32"`, lines 2.4 wide, fewer details and a light outline. They can be read down to 16 pixels.
- The biscuit is made of two ellipses in large drawings, of a single one in small drawings, turned by -38 degrees; its height is 0.9 times its width. Gradients go from `#f0a015` to `#ffd585` on top, and from `#ffd585` to `#e8960c` below.
- Lines are `#000`, dark parts `#242424`, light parts white, details `#b9bcbe` and shaded faces `#d9dadb`. Red `#d8432e`, blue `#2f86b5`, green `#1f8f5f` and yellow `#ffb619` are small touches. Colour is never the only way to tell a state.
- On a dark background, a drawing needs a light outline.
- Files are named in English after what they are for (`reminders`), not after what they show (`bell`).
- Add a drawing here first, then copy it unchanged where it is used.
