# Vault Guide Hub

A static website with 22 independent RoboForm guides. It needs no PHP, database or build step.

Website address set in all files: `https://vaultguidehub.github.io/`

## Publish on GitHub Pages

1. Sign in to GitHub with the account named **vaultguidehub**. If you don't have it, create it, or rename an account under **Settings > Account > Change username**.
2. Create a new **public** repository named exactly `vaultguidehub.github.io`.
3. Unzip the package on your computer and open the folder.
4. In the repository, choose **Add file > Upload files**. Drag in everything **inside** the folder, including the `images`, `fonts` and `tools` folders. `index.html` must be at the top level of the repository.
5. If GitHub limits how many files you can upload at once, upload the folders first and the other files second.
6. Click **Commit changes**.
7. Check that `.nojekyll` is there. Some computers hide files that start with a dot. If it's missing, choose **Add file > Create new file**, name it `.nojekyll` and commit it.
8. Open **Settings > Pages**. Choose **Deploy from a branch**, then **main** and **/ (root)**, and save.
9. Wait a few minutes and open `https://vaultguidehub.github.io/`.

### Turn on the feedback board

The Contact page sends readers to the repository's public Issues page. Open **Settings > General > Features** and make sure **Issues** is checked.

## Use a different address

Canonical links, the sitemap, social tags and the 404 page contain the full address. Change it before you publish.

**With Python:** run this in the website folder.

    python tools/set-site-url.py https://NEW-NAME.github.io/ https://github.com/NEW-NAME/NEW-NAME.github.io

**Without Python:** upload the files, press the `.` key in the repository to open the web editor, then use Search and Replace (Ctrl+Shift+H) on all files.

1. Replace `https://github.com/vaultguidehub/vaultguidehub.github.io` with your repository address.
2. Replace `https://vaultguidehub.github.io/` with your website address, ending in `/`.
3. Commit the changes in the Source Control panel.

Choose a name without "RoboForm" or a similar spelling. A look-alike address would mislead readers and could lead to a trademark complaint. Use a main site (`NAME.github.io`) when possible, because search engines read `robots.txt` only from the top level of a domain.

## Google Search Console

1. Go to https://search.google.com/search-console and add a **URL prefix** property with your website address.
2. Choose **HTML file** verification. Upload the file you get to the top level of the repository, then click **Verify**.
3. Open **Sitemaps** and submit `sitemap.xml`.
4. Use **URL Inspection** to request indexing for the home page and a few main guides.

## Bing Webmaster Tools

1. Go to https://www.bing.com/webmasters and import the site from Search Console, or add it by hand.
2. For manual verification, upload `BingSiteAuth.xml` to the top level of the repository.
3. Submit the full address of `sitemap.xml`. Yahoo's results largely come from Bing, so there's no separate Yahoo step.

## IndexNow

The key file `7c1e5f0b9a3d4e62b8f4d1a96c20e7b3.txt` is included and must stay at the top level.

1. Publish the site and open `https://vaultguidehub.github.io/7c1e5f0b9a3d4e62b8f4d1a96c20e7b3.txt`. It should show the key.
2. Run `python tools/submit-indexnow.py`. A status of 200 or 202 means the list was received.
3. Run it again only after you add or change pages.

To submit one page without Python, open this address in a browser:

    https://api.indexnow.org/indexnow?url=https://vaultguidehub.github.io/roboform-login-guide.html&key=7c1e5f0b9a3d4e62b8f4d1a96c20e7b3

Google doesn't use IndexNow. It relies on the sitemap.

## Files

| File | Purpose |
|---|---|
| `index.html`, `user-guides.html`, `faq.html` | Home, article list with search, FAQs |
| `roboform-*.html`, `how-to-use-roboform.html`, `common-roboform-problems.html` | Articles |
| `contact.html`, `about.html`, `privacy.html`, `terms.html`, `disclaimer.html`, `sitemap.html`, `404.html` | Site pages |
| `style.css`, `script.js`, `search.js` | Design, menu and contact helper, search with its index |
| `images/`, `fonts/` | Diagrams, social images, heading font (SIL Open Font License) |
| `sitemap.xml`, `robots.txt`, `.nojekyll` | Search engine and hosting files |
| `seo-metadata.csv` | Titles, descriptions, keywords and word counts |
| `tools/` | Optional scripts for the address and IndexNow |

## Look after the site

- Check the support hours, plans and system requirements against roboform.com every few months. They were last checked in December 2026.
- When you edit an article, change its visible date, `article:modified_time`, `dateModified` and the date in `sitemap.xml`.
- `search.js` holds the search index. Update the entry there if you rename an article.
- Don't add phone numbers, chat widgets or support offers. The site tells readers that it doesn't have them.

Good content and technical setup help a site get found, but nobody can guarantee a search ranking.
