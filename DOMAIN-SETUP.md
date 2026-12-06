# Connecting a custom domain to the Desrein Studios site

Nothing here costs money until you buy a domain. GitHub Pages itself is free. Any registrar works, including Cloudflare, Namecheap, GoDaddy and Hostinger.

The site is already built so that adding a domain does not require a code change. After DNS is in place and the domain is added in the repository settings, re-run the **Deploy site** workflow (or push any commit). Canonical URLs, the sitemap, `robots.txt`, Open Graph tags and the 404 page will switch to the new domain and to paths at the site root (`/`).

Official reference: [Managing a custom domain for your GitHub Pages site](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site). The IP addresses below were checked against that page.

## 1. (Recommended first) Verify the domain with GitHub

This stops anyone else on GitHub from pointing your domain at their Pages site.

1. Open GitHub → your profile photo → **Settings** → **Pages** (under Code, planning, and automation). This is the *account* Pages settings, not the repository's.
2. Add the apex domain (for example `desreinstudios.com`) and follow the TXT-record instructions GitHub shows.
3. Wait until GitHub marks it verified.

Do this before, or at least just as, you attach the domain to the repository.

## 2. DNS records

At your registrar, create the records below. Replace `desreinstudios.com` with the domain you buy. DNS can take up to 24 hours to propagate (often much less).

### Apex (desreinstudios.com)

Create **four A records** and **four AAAA records**. The host or name is usually `@`.

| Type | Name | Value |
|------|------|--------|
| A | `@` | `185.199.108.153` |
| A | `@` | `185.199.109.153` |
| A | `@` | `185.199.110.153` |
| A | `@` | `185.199.111.153` |
| AAAA | `@` | `2606:50c0:8000::153` |
| AAAA | `@` | `2606:50c0:8001::153` |
| AAAA | `@` | `2606:50c0:8002::153` |
| AAAA | `@` | `2606:50c0:8003::153` |

If the registrar offers an ALIAS or ANAME record for the apex, you may point `@` at `anujbudhwar455-png.github.io` instead of the A/AAAA set. The A and AAAA records above are the values GitHub documents and work everywhere.

Remove any default A, AAAA, or ALIAS record the registrar created automatically (some point `@` at a parking page).

Do **not** create a wildcard record such as `*.desreinstudios.com`. GitHub warns that wildcards can be taken over even after you verify the apex.

### www

Create one **CNAME** record:

| Type | Name | Value |
|------|------|--------|
| CNAME | `www` | `anujbudhwar455-png.github.io` |

The value is the *account* Pages host. Do not append `/desrein-studios` or any other repository name. Do not point it at a `*.pages.github.io` address.

Once both the apex and `www` are set, GitHub Pages will redirect between them automatically, according to whichever domain you enter in the repository setting in step 3.

## 3. Add the domain in the repository

1. Open the repository → **Settings** → **Pages**.
2. Under **Custom domain**, type the apex (for example `desreinstudios.com`) and click **Save**.
3. Wait until the DNS check succeeds.
4. Tick **Enforce HTTPS**. GitHub may take up to 24 hours to offer this checkbox after DNS is correct. Tick it as soon as it is available.

Note, from GitHub's own docs: when the site is published with a GitHub Actions workflow (this one is), GitHub does **not** add a `CNAME` file to the repository, and a `CNAME` file is not required for routing. Adding the domain in Settings is enough for Pages to serve it.

The deploy workflow reads the domain from Settings on the next run (or from a `CNAME` file if you later add one yourself). After you click Save in step 2, go to the **Actions** tab and run **Deploy site** again so titles, the sitemap and Open Graph tags pick up `https://your-domain`.

## 4. Check it

```bash
# Apex A records should list the four GitHub addresses
dig desreinstudios.com +noall +answer -t A

# Apex AAAA records should list the four GitHub IPv6 addresses
dig desreinstudios.com +noall +answer -t AAAA

# www should CNAME to anujbudhwar455-png.github.io
dig www.desreinstudios.com +nostats +nocomments +nocmd
```

Then open `https://your-domain` and `https://www.your-domain` in a browser and confirm HTTPS is on.

## 5. Google Search Console (optional, after the domain is live)

1. Add the domain as a property in [Google Search Console](https://search.google.com/search-console).
2. If you use the HTML-tag method, copy only the `content` value from the meta tag Google shows you.
3. In this repository, open `src/content.py` and set:

   ```python
   GSC_VERIFICATION = "paste-the-token-here"
   ```

4. Commit and push to `main`. The workflow will rebuild and insert:

   ```html
   <meta name="google-site-verification" content="paste-the-token-here">
   ```

Leave `GSC_VERIFICATION = ""` until you have that token. Do not paste the entire meta tag into the file.

## If something fails

- Confirm the A/AAAA values still match [GitHub's current list](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site) (they change rarely).
- Confirm `www` points at `anujbudhwar455-png.github.io` with no repository path.
- Re-run **Deploy site** after the domain is saved in Settings → Pages.
- If GitHub says the domain is already in use, remove it from any other repository first, then add it here.
