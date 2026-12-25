# oqza.com

Website of OQZA. English at `/`, Turkish at `/tr/`. Plain static files: no JavaScript, no cookies and no third-party requests.

| Path | Content |
|---|---|
| `content.py` | All text, as (English, Turkish) pairs, and the standards matrix |
| `build.py` | Page templates |
| `assets/` | Styles, fonts, demo recordings |
| everything else | Generated pages. Do not edit them by hand |

After changing `content.py` or `build.py`, regenerate the pages and commit the result:

```bash
python3 build.py
```

Preview at http://localhost:8000:

```bash
python3 -m http.server 8000
```

## Before going live

- The mailbox in `CONTACT` (`content.py`) must exist.
- GitHub Pages must serve this repository from the `main` branch, root folder.

## Demo recordings

The Trace and Synth recordings show the real applications running on synthetic data. Insight and N2 Pool are cut or re-encoded from recordings in their own repositories. Check new recordings for e-mail addresses, phone numbers and subscriber data before adding them.

Fonts in `assets/fonts` are under the SIL Open Font License.
