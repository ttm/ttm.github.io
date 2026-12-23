# ttm.github.io

Source of [ttm.github.io](https://ttm.github.io), Renato Fabbri's homepage and blog.
It is a Jekyll site built by GitHub Pages (the `github-pages` gem pins Jekyll 3.10).

- [`AGENTS.md`](AGENTS.md): how AI agents publish here (`CLAUDE.md` and `GEMINI.md` import it).
- [`TODO.md`](TODO.md): open tasks.

## Run it locally

```sh
bundle install
bundle exec jekyll serve   # http://localhost:4000 (also: ./runme.sh)
```

For a fresh install use Ruby 3.3, the version [GitHub Pages builds with](https://pages.github.com/versions/).
On a Mac with Ruby 3.0, the `json` gem failed to compile in October 2026.

`Gemfile.lock` is not tracked: GitHub Pages ignores it and builds with its own gem versions, and a
committed lockfile only drew security alerts for gems that run on your machine alone. `bundle install`
(or `bundle exec`, with the gems already installed) writes a local one.

## Publish

Push to `master`. GitHub Pages rebuilds the site, usually in under a minute:

```sh
gh run list --workflow pages-build-deployment --limit 3
```

A push that lands during a build cancels it, and GitHub reports the cancelled build as "Page build
failed". That is harmless: the next build includes both pushes.

## Where things live

| Path | What it is |
|------|------------|
| `_posts/` | Posts. The URL comes from the categories and the front-matter `date`. |
| `_layouts/post.html` | Post page: title, date, reading time, tags, BioSynCare box, previous/next links, comments. `article` renders the same, and recent posts use it. |
| `_layouts/impress*.html` | The impress.js slide decks (doctoral defense, Lappis). |
| `_includes/` | Head (SEO tags, theme, MathJax), header, footer, social links, logo, comments, BioSynCare box. |
| `_sass/`, `css/main.scss` | Styles. Colors are CSS custom properties in `_sass/_base.scss`, with a light and a dark set. |
| `assets/` | Images, and the audio and example scripts that posts link to. |
| `assets/js/site.js` | Theme toggle, homepage post filter, contents for long posts, heading links, copy buttons, back-to-top. |
| `_data/navigation.yml` | Header links. |
| `_data/projects.yml` | The Projects cards on the homepage (title, kind, icon, description, links). |
| `_data/topics.yml` | The homepage topics. Each topic filters the post list; posts are matched by their tags, categories or title words, so new posts usually need no changes here. |
| `_data/comments.json` | Comments from GitHub Discussions, written by `scripts/comments.py` (see [Comments](#comments)). Don't edit by hand. |
| `_data/comments_archive.json` | The 7 comments from the Disqus years (2017-2025), shown before the GitHub ones. |
| `cso-app/`, `silencing-mind-app/` | Standalone interactive pages, with no build step and no outside libraries. |
| `tools/` | Interactive pages inside the site's layout: the BioSynCare session finder. |
| `scripts/`, `.github/workflows/` | Maintenance scripts and the workflows that run them (see [Workflows](#workflows)). |
| `feed.xml`, `robots.txt`, `404.html` | RSS feed with the 10 latest posts, sitemap list, error page. |
| `presentation.html`, `presentation/`, `diversities/` | Leftovers, still published: an impress.js demo and old notes. |

Jekyll also publishes new files and folders at the root, even Markdown without front matter. List
documents and tools under `exclude` in `_config.yml` to keep them off the site.

`/music/`, `/orthopolity/` and a few other paths on ttm.github.io are the Pages sites of the
repositories with those names. A local build doesn't have them, and no folder here should take their names.

## Post front matter

```yaml
---
layout: article         # or post; both render the same way
title: "Title"
date: 2026-10-15 13:48:00 +0200   # changing the day changes the post's URL
description: "One or two sentences for search results and link previews."
tags: [first tag, second tag]   # a YAML list; a plain string is split into words
# Only when needed:
lang: it                # the post is not in English
image: /assets/cover.png   # link-preview image, instead of assets/og-image.png
comments: false         # hide the comments section, which posts show by default
published: false        # keep the post off the site
math: true              # load MathJax even without $$...$$ in the post
biosyncare_cta: false   # or true (see "BioSynCare links")
permalink: /2026/10/15/slug.html   # pin the URL
redirect_from: [/2026/10/14/slug.html]   # old URLs that lead here
---
```

Without a `description`, search engines and link previews show the post's first paragraph, which is
"Table of Contents" for posts that start with one. The site doesn't show `excerpt` anywhere.

Write math as `$$...$$`: inside a sentence it renders inline, and on a paragraph of its own as a
display equation. `\(...\)` and `\[...\]` do not work here (Markdown drops the backslashes).
`python3 scripts/math_delimiters.py` reports posts that use them, and `--fix` converts them.

## Dates and URLs

- Keep post dates and categories stable: they are part of each post's URL, and old links depend on
  them. `redirect_from` (jekyll-redirect-from) can forward an old URL if one must change.
- Don't rename post files: comments are matched to posts by the file's path.
- The front-matter `date` wins over the date in the file name. Three posts from 2025 have different
  dates in the two places; leave them that way.
- Post dates and URL dates are computed in the `timezone` set in `_config.yml` (Europe/Rome, `+0100` in
  winter and `+0200` in summer). A post dated near midnight in another offset can land on a different
  day; pin its URL with `permalink` if needed.
- A future `date` does not schedule a post. The build leaves the post out, and it appears with the
  first push after that time.

## BioSynCare links

English posts tagged `sensory-stimulation` or `BioSynCare` end with a box that invites readers to try the
app (`_includes/biosyncare-cta.html`). `biosyncare_cta: true` adds it to any other English post, and
`biosyncare_cta: false` removes it.

Links to biosyncare.com carry UTM tags, so that BioSynCare's analytics can tell where visitors come from:
`?utm_source=ttm_blog&utm_medium=referral&utm_campaign=<place>`. The campaigns in use are:

- `post_cta` for the box and `post_text` for links in a post's text, both with the post's slug as
  `utm_content`;
- `homepage_intro` and `homepage_projects` for the homepage;
- `session_finder`, `seven_day_routine` and `about` for those three pages.

The plans and prices are written in two files. When BioSynCare changes them, update both:

- `tools/biosyncare-session-finder.html`: the text, and the amounts in cents in `calc`.
- `_posts/2026-12-08-a-practical-guide-to-rhythmic-sound-and-guided-breathing.md`: the section on
  Premium and its price table.

These two files and the box also say that a browser session needs no account or payment card, and that
BioSynCare is for wellness, not diagnosis or treatment. Keep the second statement in all three.

## Comments

Comments are this repository's [GitHub Discussions](https://github.com/ttm/ttm.github.io/discussions),
shown under each post as plain HTML (no third-party script). A post's first commenter starts its
discussion with the post's "Comment on GitHub" button, which opens GitHub's form prefilled with a
link to the post and a hidden marker holding its source path. Later commenters join that discussion.
Pages such as `about.md` have comments only if they set `comments: true`.

The "Comments" workflow runs `scripts/comments.py` whenever a discussion or comment changes, and
"Comments daily" starts it once a day. It matches discussions to pages by the marker and writes
`_data/comments.json`, then pushes it, and the site rebuilds a minute or two later.

To moderate, hide (minimize) or delete the comment on GitHub, and it leaves the page too. A deleted
comment goes within minutes. GitHub has no workflow event for hiding one, so that waits for the daily
run unless you start the workflow yourself with `gh workflow run Comments`.

To run the script by hand (on a Mac with Python from python.org, also set
`SSL_CERT_FILE=/etc/ssl/cert.pem` for the last command):

```sh
python3 -m pip install pyyaml
python3 scripts/comments.py --list                          # pages that take comments, and their URLs
GITHUB_TOKEN=$(gh auth token) python3 scripts/comments.py   # write _data/comments.json
```

## Workflows

| Workflow | Runs | What it does |
|----------|------|--------------|
| Check posts | on pushes that touch `_posts/` | Converts `\(...\)` and `\[...\]` math to `$$...$$`. |
| Comments | when a discussion or comment changes | Writes `_data/comments.json`. |
| Comments daily | once a day | Starts "Comments", for changes that trigger nothing, such as hiding a comment. |
| Render subtraction newsletter PNGs | on pushes that touch the three `assets/subtraction-*.svg` files | Renders them as 1920×1080 PNGs for a newsletter. |

All but "Comments daily" push their result to `master` as `github-actions[bot]`, so pull before you
push. The site rebuilds after their pushes as it does after yours.

GitHub starts the daily run late, by 8 hours on a typical day and sometimes by almost 24. It also
disables workflows that have a schedule after 60 days without activity in the repository. That is why
the daily run is separate: new comments keep appearing without it. To turn it back on, run
`gh workflow enable "Comments daily"`.
