# Jane The Train Driver — GitHub Pages website

This is a complete portable copy of the public website, recovered from the latest saved ChatGPT Sites source on 28 December 2026. It includes the actual website code, original book covers, short video, four printable colouring activities, direct Amazon links and the current official enquiry email.

## Publish on GitHub Pages

1. Extract this ZIP file. Do not upload the ZIP itself.
2. On your GitHub repository, select **Add file** > **Upload files**.
3. Upload the extracted files and the entire `assets` folder, keeping the folder structure. Make sure `index.html` is at the top level of your repository, not in a second enclosing folder. Use a public repository if using GitHub Free.
4. Commit the uploaded files to the `main` branch.
5. Open your repository's **Settings** > **Pages**. Under **Build and deployment**, select **Deploy from a branch**, choose `main` and `/(root)`, then save.
6. Wait for GitHub Pages to finish building. Use the website address GitHub displays in the Pages settings.

You can open index.html in a browser locally, too. The pages require no server software, package installation or API keys.

## Website files

- index.html — main homepage, styling and JavaScript.
- colouring.html — the four printable activities.
- assets/book-cover.webp — original Bullied book cover.
- assets/boys-adventure-cover.png — the Boys’ Adventure Edition cover.
- assets/jane-video.mp4 — promotional video.
- assets/jane-colouring-sheet.png — four colouring illustrations.
- robots.txt — crawler instructions.
- .nojekyll — tells GitHub Pages to serve the static files as-is.
- sitemap.xml.template — a sitemap template for your new URL.
- configure-seo.py — optional helper to generate the correct sitemap and canonical/social URLs after GitHub gives you the website address.

## Google Search

The titles, descriptions and content remain search-friendly. Your old ChatGPT Sites address and its Google verification tag were not transferred to the new website, because verification and sitemap URLs depend on the new property.

Once GitHub gives you your full website URL, you can ask ChatGPT to prepare the final sitemap for it. Alternatively, if Python is installed on your computer, run:

    python configure-seo.py https://YOUR-USERNAME.github.io/YOUR-REPOSITORY/

Then upload the regenerated website files and sitemap.xml. Register the new URL prefix in Google Search Console, select a fresh HTML verification tag, add it to index.html and submit sitemap.xml. Do not delete the verification tag from the existing live website if you still use it.

The existing ChatGPT Sites version is unaffected by this export.

Official publishing guide: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
