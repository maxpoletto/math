# Publishing Math on maxp.net

Use sibling checkouts of `math`, `www-maxpdotnet` and `system`. Run the
commands below from `math`. The site integration adds the shared stylesheet
and breadcrumbs to HTML pages with explicit `<head>` and `</body>` tags.

## First rollout

Follow **First rollout from the Mac** in `../www-maxpdotnet/README.md`.
Start with `make personal-check` in `../system/ansible`. After reviewing
the diff, run `make personal` there. That playbook creates `/var/www/math`
and configures the authenticated staging route. The check alone leaves
the server unchanged.

Run `make deploy-includes-staging` in `../www-maxpdotnet` before the first
Math staging upload. After testing, run `make deploy-includes-prod` in
`../www-maxpdotnet` and `make deploy-prod` in Math. Finish with
`make maxpdotnet-check` and `make maxpdotnet` in `../system/ansible` to
switch the production route. Subsequent releases need only the commands
below.

## Routine updates

| Command | What it does |
| --- | --- |
| `make preview` | Build with the site's footer, breadcrumbs and styles. Open <http://127.0.0.1:8000/math/>. |
| `make deploy-staging` | Build and upload only Math. Review <https://stage.maxp.net/math/>. |
| `make deploy-status` | Show the current staging, production and previous production release hashes. |
| `make deploy-prod` | Promote the current staging release to <https://maxp.net/math/> without rebuilding. |
| `make rollback` | Swap production with the previous promoted release. Staging stays put. |
| `make prune-check` | List unreferenced releases on the server without removing them. |
| `make prune` | Run the same cleanup that follows staging and promotion. |

Successful staging uploads and promotions keep only the releases linked
by `staging`, `production` and `previous`. Rollback goes back one release.

Check the staging hash again if anyone might have staged another build since
your review. A rollback needs two distinct production releases. It affects
only Math. The main site owns the shared files under `/includes/`.

`make site` assembles the same preview without starting the server. Set
`SITE` to the site checkout, `PUBLISH` to the publishing helper or `PORT`
to the preview port to override the defaults.
