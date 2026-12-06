# Desrein Studios website

Public site for [Desrein Studios](https://desreinstudios.com), the independent brand of Anuj Budhwar.

This repository holds the source. GitHub Actions builds the static site and publishes it to GitHub Pages. No framework is required: Python 3 in `src/build.py` is enough. Images are already in `src/assets/`.

## Local build

```bash
cd src
SITE_URL=https://anujbudhwar455-png.github.io/desrein-studios BASE_PATH=/desrein-studios/ OUT=../site-release python3 build.py
```

On a custom domain, use `SITE_URL=https://your-domain` and `BASE_PATH=/`.

The build writes `robots.txt` and `sitemap.xml` against `SITE_URL`, and a `.nojekyll` file so GitHub Pages serves the files as they are.

## Custom domain

Buy the domain yourself, then follow [DOMAIN-SETUP.md](DOMAIN-SETUP.md). You only need DNS records, the domain field in repository Settings → Pages, and one more workflow run. No code change is required.
