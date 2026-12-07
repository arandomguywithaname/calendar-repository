# Gravita Empresarial, S.L. — website

Plain static HTML/CSS in four languages. No scripts, no cookies, no analytics,
nothing loaded from other servers. Works on any static web server.

| Path | Page |
|---|---|
| `index.html` | English |
| `es/index.html` | Spanish |
| `ru/index.html` | Russian |
| `lv/index.html` | Latvian |
| `aviso-legal.html` | Aviso legal (Spanish; the owner's text goes in unchanged) |
| `style.css` | All styles, light and dark mode |
| `favicon.svg`, `robots.txt` | Tab icon; search-engine block for the test phase |

## Family photo
Save the photo as `images/family.jpg` (landscape, about 1200×900 px or larger),
then run the build below. The photo appears at the front of every language
version. Without the file, the orbit drawing is shown instead. Remove location
data (EXIF/GPS) from the photo before uploading it.

## Changing the text
All text for all four languages is in `scripts/build-gravita.py` (the `TEXT`
section and `EMAIL`). Edit it there, then from the repository root run:

    python3 scripts/build-gravita.py

Do not edit the generated `index.html` files by hand; the next build overwrites them.

## Before public launch
1. Set the final email (`EMAIL`) and registered office (`office_value`) in the build script.
2. Paste the aviso legal text into `aviso-legal.html`.
3. Remove the `<meta name="robots" content="noindex, nofollow">` line (build script `head()`) and delete `robots.txt`.

## Preview on your computer
From the repository root: `npm run site:gravita`, then open http://localhost:8080.

## Deploy
Copy the whole folder (keeping `es/`, `ru/`, `lv/`) into the server's web root.
