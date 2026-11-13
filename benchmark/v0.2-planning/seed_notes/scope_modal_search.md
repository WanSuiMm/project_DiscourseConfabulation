# Scope/modal search log (2026-11-12)

仅记录检索词和核对路径；不把检索摘要当作关系证据。

## Existing-priority sources

- `site:discuss.python.org/t/70861 0-based 1-based indexing "I changed my mind"`
- `site:discuss.python.org/t/98034/17 zipapp Josh Paul scope`
- `https://discuss.python.org/t/98034.json` posts 15/17/18 (check quote author vs enclosing post author)
- `Pre-PEP Locking PEP 723 single-file script zipapp withdraw`
- `site:discuss.python.org/t/46593/298 Brett hash algorithm question`
- `site:discuss.python.org/t/46593/301 Alyssa direct response to Brett`
- `site:discuss.python.org/t/69721/85 PEP 751 graphs hash`
- `site:discuss.python.org/t/42001 changed my mind memoryview`
- `read-only visibility Rust Internals revision`
- `github pytest pull 7330 required_plugins review identifier behavior`
- `github pytest issue 7245 import-mode importlib default discussion`
- `github pytest pull 2445 warning filters captureWarnings release block`

## New-source search

- `site:github.com/tc39/notes WeakRefs changed my mind cleanupSome`
- `TC39 July 21 2020 meeting notes WeakRefs CleanupSome Stage 4`

## Direct pages / records opened

- Python Discussions: `/t/70861`, `/t/98034`, `/t/46593?page=15`, `/t/69721/85`, `/t/42001?page=2` and public `.json` streams for post anchors. Reopened `/t/98034.json` posts 15/17/18 and `/t/46593.json?page=15` posts 295/298/301; confirmed #17 is Josh, #18 quotes Paul's scope restriction, #295 is Alyssa context, #298 is Brett's hash question, and #301 is Alyssa's direct answer.
- Rust Internals: `/t/pre-rfc-read-only-visibility/11280` and public `.json` stream.
- GitHub: `pytest-dev/pytest` PRs #2445 and #7330, issue #7245, plus public PR review/comment records.
- TC39: GitHub notes page and `raw.githubusercontent.com/tc39/notes/main/meetings/2020-07/july-21.md`.

## Verification policy used

1. Require at least two linked turns that identify proposal, feedback, revision object, and current commitment.
2. Keep local scope changes separate from global withdrawal or community acceptance.
3. For modal/conditional cases, preserve future/conditional wording and any later narrowing; do not convert intention into shipped behavior.
4. Keep quotes short: no candidate exceeds 25 quoted English words per source.
5. Count PY06/PY07 once because both are the same PEP 751 hash-policy episode.
6. Replace researcher-added ellipses with contiguous source substrings; retain quote-author and enclosing-post-author separately when Discourse embeds a quoted turn.

