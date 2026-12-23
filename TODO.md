# Open tasks

What this repository needs next, with the most important first in each section. Checked on
22 December 2026. Delete a task in the commit that finishes it, and add new ones as you find them.

Tasks marked **(Renato)** need Renato's decision or GitHub account. The others are ready to do.

## Do next

### Keep new comments working when the repository is quiet

GitHub [disables scheduled workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)
in a public repository after 60 days without activity. This one last went that long without a commit
from August 2025 to October 2026 (423 days). The daily schedule sits in the same workflow that publishes
new comments, so those may stop too: GitHub's documentation doesn't say whether the workflow's other
triggers keep working.

- Do: move `schedule` from `.github/workflows/comments.yml` to a small workflow of its own that runs
  `gh workflow run Comments` (it needs `permissions: actions: write`).
- Done when: a manual run of the new workflow starts "Comments", and `comments.yml` has no `schedule`.

### Test the comments once, end to end (Renato)

Comments moved to GitHub Discussions on 23 October 2026. Nobody has posted one since, so the full path
has only been tested with made-up data.

- Do: press "Comment on GitHub" under a post, add a line below the prefilled text, and submit it.
  Once it shows under the post, delete the discussion.
- Done when: the comment appeared under the post within a few minutes and then disappeared again.

### Update the GitHub Actions versions

Workflow runs warn that `actions/checkout@v4` and `actions/setup-python@v5` target Node.js 20, which
GitHub has deprecated. For now GitHub forces them to run on Node.js 24.

- Do: change both to `@v7` in the three files in `.github/workflows/`. Version 7 runs on Node.js 24, and
  its breaking changes don't affect these workflows.
- Done when: a new run of each workflow shows no Node.js warning in `gh run view`.

### Fix dead links

- `_posts/2026-11-03-the-next-intelligence-breakthrough-is-subtraction.md` links twice to
  `https://atlas.cern/tags/sonification`, which is gone. CERN's record of the paper "ATLAS data
  sonification" works: `https://cds.cern.ch/record/2201663`.
- `_posts/2017-09-10-sbcm.markdown` links to `http://users.auth.gr/emilios/`, on a service the
  university closed. Archived copy: `https://web.archive.org/web/20170526200201/http://users.auth.gr/emilios/`.
- `_posts/2017-09-22-semantic.md` shows its first link as plain text, because the address is in square
  brackets. Write `[OBO Foundry Principles](http://obofoundry.org/principles/fp-000-summary.html)`.
- Three posts from December 2015 (`semantic-social-networks`, `sparql-endpoint-up-again` and
  `semantic-web-issues`) link to files in `github.com/ttm/percolation/blob/master/` that no longer exist
  and were never archived. Turn those links into plain text.

### Finish or hide "1etteratura" (Renato)

`_posts/2024-08-14-1etteratura.md` has been online since August 2024 with only the heading "Heresies".
Write it, or set `published: false`.

## Improve

### Tag the remaining BioSynCare links

Five links reach biosyncare.com without UTM tags, so its analytics can't tell where those visits come
from. They are in the `intro` of `_config.yml` and in the text of these posts:

- `_posts/2025-05-16-sensory-stimulation.md` (put the tags before the `#`)
- `_posts/2026-10-15-the-sensory-singularity.md`
- `_posts/2026-10-19-living-long-enough-to-reach-the-singularity.md`
- `_posts/2026-10-19-the-sensory-side-of-an-open-ended-life.md`

Use the format in "BioSynCare links" in `README.md`, with a new campaign for links inside a text, and
add the campaign to that section. Entries in reference lists can stay as they are.

### Connect the Orthopolity post to its site (Renato)

`_posts/2024-08-14-power.md` and [ttm.github.io/orthopolity](https://ttm.github.io/orthopolity/) don't
mention each other, and the site's repository has a newer article, dated 12 December 2026. Add a dated
note at the top of the post that points to both. Decide whether Orthopolity also gets a card in
`_data/projects.yml`.

### Show the subtraction article's cover in link previews

`assets/subtraction-intelligence-cover.png` exists, but links to the article show the site's default
image. Add `image: /assets/subtraction-intelligence-cover.png` to the front matter of
`_posts/2026-11-03-the-next-intelligence-breakthrough-is-subtraction.md`.

### Remove the HTTPS redirect script

The first script in `_includes/head.html` moves plain-HTTP visits to HTTPS, and its comment says that
"Enforce HTTPS" is off. It is on now, and the server redirects those visits itself. Delete the script.

### Write descriptions for six old posts

These have no `description`, and their previews show a stray first line or the site's own description:
`2015-12-01-resume-doctorate`, `2017-05-03-presentation2`, `2017-09-11-list-of-articles`,
`2017-11-02-vim-swp-swo`, `2017-12-20-notes-on-colin-ware` and `2018-10-06-lappis-presentation`.

## Clean up

### Merge or delete `_posts/cr.md` (Renato)

Jekyll ignores this file because its name has no date. It repeats `_posts/2017-09-22-cr.md` with four
more lines, on "multiple modes for writing". Move them to the published post if they matter, then
delete the file.

### Remove unused files (Renato)

This command lists 19 files in `assets/` that no page uses. They take 10 MB, 7.7 MB of it `logo.svg`:

```sh
git ls-files assets | while read -r f; do
  git grep -qF "${f##*/}" -- . ':(exclude)TODO.md' || echo "$f"
done
```

Also unused: `favicon_back.ico`, `presentation.html`, `presentation/`, `diversities/`, the unpublished
posts `2015-11-30-welcome-to-jekyll` and `2017-05-03-presentation`, and `_layouts/impress.html`, which
only the second of them uses. Other sites may link to the published files, so decide which ones can go.

### Delete old branches (Renato)

These five branches on GitHub are fully merged:

```sh
git push origin --delete codex/enhance-blog-content codex/fix-dark-mode-toggle-button-position \
  codex/fix-toggle-dark-mode-button-visibility \
  codex/place-dark-mode-toggle-between-homepage-and-about-me \
  sensory-stimulation-audio-examples
```

### Fill in the repository's GitHub page (Renato)

- The description, website and topics are empty.
- There is no Sponsor button. It needs `.github/FUNDING.yml` with `github: ttm`, and "Sponsorships"
  turned on in the repository's settings.
- There is no license, so by default nobody has permission to reuse the code or the posts. Add one if
  you want to allow it.
