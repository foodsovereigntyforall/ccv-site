# To do (temporary file)

Delete this file once both tasks are done, and remove it from `exclude` in
`_config.yml`.

## Move to the organization's GitHub account

1. Transfer the repo to the organization.
2. In the new repo, go to **Settings → Pages** and set the source to
   **GitHub Actions**.
3. Update `url` and `baseurl` in `_config.yml`, and the addresses in
   `README.md`.
4. Run the deploy workflow and check the new address. Links to the old GitHub
   Pages address should be assumed to stop working.

## Move to the custom domain

1. In **Settings → Pages**, set the custom domain to
   `foodsovereigntyforall.com`. (A `CNAME` file is not needed with this deploy
   workflow.)
2. In `_config.yml`, set `url` to `https://foodsovereigntyforall.com` and
   `baseurl` to `""`.
3. Point the domain's DNS at GitHub Pages.
