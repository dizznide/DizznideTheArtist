# Dizznide Landing Page

This repository contains a landing page for Dizznide with interactive visuals, music links, social links, and a cinematic black-and-orange theme.

## GitHub Pages Deployment

The static site is ready in the `docs/` folder. To host it with GitHub Pages:

1. Create a new GitHub repository (for example: `dizznide-landing`).
2. Copy this project into the repository and commit the files.
3. Push the repository to GitHub.
4. In GitHub, go to `Settings` > `Pages`.
5. Set the source to the `main` branch and the `docs/` folder.
6. Save the settings.

After a few minutes, the site will be available at:

`https://<your-github-username>.github.io/<repo-name>/`

## Custom Domain

This project already includes a `CNAME` file for `dizznidetheartist.com`.

For IONOS, point the domain to GitHub Pages using these records:

- `A` record to `185.199.108.153`
- `A` record to `185.199.109.153`
- `A` record to `185.199.110.153`
- `A` record to `185.199.111.153`

If you want `www.dizznidetheartist.com` to work too, add a `CNAME` record for `www` pointing to:

- `your-github-username.github.io`

Then wait a few minutes for GitHub Pages to propagate.

## Notes

- The `docs/index.html` file is a static export of the landing page and is compatible with GitHub Pages.
- The Flask app in `app.py` is for local development only.
- If you want help connecting this to your GitHub account or configuring a custom domain, I can guide you through the exact steps.
