# Cultivating Community website

This is the website for **Cultivating Community: Food Sovereignty for All**.
Everything needed to build the site lives in this repository (a "repo", which is
a project folder that keeps a history of every change).

Current address: https://foodsovereigntyforall.com

## How it works

**GitHub Pages** (sometimes called "GitHub sites") is GitHub's website hosting.
It takes the files in a repo and publishes them as a website.

**Jekyll** is a tool that builds the website. We write each page as a simple text
file, and Jekyll adds the shared parts (menu, footer, styling) to turn it into a
finished web page.

So the process is:

1. Someone changes a file.
2. The change is saved to the `main` branch (the official copy of the site).
3. GitHub runs Jekyll and publishes the result, usually within a few minutes.

**Anything saved to `main` goes live on the public website.**

## Making a small edit

Most pages are [Markdown](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
files (ending in `.md`), which are plain text with a few symbols for headings,
links and bold text.

| To change | Edit this file |
| --- | --- |
| About › Partners page | `partners.md` (logos in `_data/partners.yml`) |
| About › Team page | `team.md` |
| Programs page | `programs.md` |
| Events page | `events.md` |
| Volunteer page | `volunteer.md` |
| Donate page | `donate.md` |
| Shop page (not in the menu yet) | `shop.md` |
| Menu links | `_data/navigation.yml` |

To edit in your web browser:

1. Sign in to GitHub and open the file in this repo.
2. Click the pencil icon.
3. Make your change. Leave the block between the `---` lines at the top as it is.
4. Click **Commit changes**, choose the option to create a new branch, and open a
   **pull request**. This lets someone review the change before it goes live.

To check whether the site published successfully, open the **Actions** tab. A
green check means it worked and a red X means it failed.

---

## Technical reference

For developers and AI agents.

### Stack and deployment

- Static site built with Jekyll 4.4 on Ruby 3.4 (see `.ruby-version`).
- `.github/workflows/pages.yml` builds and deploys on every push to `main`, and
  can also be run manually. It overrides `baseurl` with the value GitHub Pages
  reports.

### Run locally

Requires Ruby 3.4 and Bundler.

```sh
bundle config set --local path vendor/bundle
bundle install
bundle exec jekyll serve --livereload
```

Then open http://127.0.0.1:4000/. Restart the server after changing
`_config.yml`.

### Conventions

- Use the `relative_url` filter for internal links and assets, so they keep
  working when `baseurl` changes.
- Files are published unless listed under `exclude` in `_config.yml`.
- Never commit API keys or other secrets.

### Chat widget (currently hidden)

- The include in `_layouts/default.html` is wrapped in Liquid comment tags.
  Remove those tags to show the widget again.
- `app.py` is a placeholder FastAPI service with no AI model connected; its chat
  endpoint returns a 501 error. GitHub Pages cannot run it.
- The assistant's persona and instructions are in
  `docs/monique-instructions.md`.
- The widget calls `http://localhost:8000/api/chat` and falls back to canned
  replies when that request fails.
- Before turning it back on for the public: remove or replace the `localhost`
  request in `_includes/chatbot.html`, and escape message text instead of
  inserting it with `innerHTML`.
