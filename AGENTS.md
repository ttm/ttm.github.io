# Notes for agents publishing to ttm.github.io

Jekyll site built by GitHub Pages from `master`. Commit and push directly to
`master` (no pull requests). Pull first: posts are also published from other
machines, and workflows push commits too. See `README.md` for the layout of the
repository.

`TODO.md` lists the open tasks. Delete a task in the commit that finishes it,
and add problems you find but don't fix.

## Writing a post

Create `_posts/YYYY-MM-DD-slug.md` with front matter like:

```yaml
---
layout: article
title: "Title"
date: 2026-10-15 13:48:00 +0200
author: Renato Fabbri
description: "One or two sentences for search results and link previews."
tags:
  - artificial-intelligence
  - sensory-stimulation
lang: en            # it, pt, ... for posts not in English
comments: true
published: true
---
```

- Set `date` to the time of publishing, with Rome's offset: `+0100` in winter,
  `+0200` in summer. The wrong offset near midnight changes the day in the URL.
  A post dated in the future stays off the site until the first push after that
  time. To hold a post back, use `published: false`.
- Always write a `description`; without one, previews show the first paragraph.
- `tags` must be a YAML list. Homepage topics come from tags (see
  `_data/topics.yml`), so reuse the tags of recent posts where they fit.
- Never change the `date` or URL of a published post. If a URL must change, add
  `redirect_from:` with the old path.
- Do not add a hand-written table of contents; long posts get one automatically.
- Posts get a comments section backed by GitHub Discussions (see `README.md`);
  `comments: false` hides it. Never rename a published post's file: comments
  are matched to posts by the file's path.
- Posts tagged `sensory-stimulation` or `BioSynCare` end with a BioSynCare box;
  `biosyncare_cta: false` removes it. Before linking to biosyncare.com or
  mentioning its plans or prices, read "BioSynCare links" in `README.md`.

## Math

Kramdown, the Markdown engine, only recognizes `$$...$$` as math:

- Inline: `the encoding $$E$$ maps $$X(t)$$ to $$S(t)$$` (inside a sentence).
- Display: `$$` on a line of its own, the formula, then `$$`, with blank lines
  before and after.

Do **not** use `\(...\)` or `\[...\]`: Markdown drops the backslashes and the
formula appears as plain text. Before pushing, run:

```sh
python3 scripts/math_delimiters.py          # reports LaTeX-style delimiters
python3 scripts/math_delimiters.py --fix _posts/YOUR-POST.md   # converts them
```

If a post reaches `master` with them anyway, the "Check posts" workflow converts
them and pushes the fix as a commit by `github-actions[bot]`, so pull before your
next change.

## Other files

Jekyll publishes new files and folders at the root. Add documents and scripts
that don't belong on the site to `exclude` in `_config.yml`.

## Checking the site

```sh
bundle exec jekyll serve --livereload   # http://localhost:4000
gh run list --workflow pages-build-deployment --limit 3   # after pushing
```

A build takes about a minute. One marked `cancelled` was replaced by a newer
push, so look at the newest.
