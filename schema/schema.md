# RecArch card schema (v0.1)

One YAML file per system in `data/systems/<id>.yaml`. `build.py` validates every card and fails the build on errors.
Rule: every claim must come from a listed source. If a source does not say, use `null` and list the field in `unknown_fields`. Never guess.

| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string (slug) | yes | Must equal the file name without `.yaml` |
| `name` | string | yes | System / paper name |
| `company` | string | yes | Organisation that built it |
| `surface` | string | yes | Product surface, or what the source actually evaluates |
| `year` | int | yes | Year of first public disclosure (arXiv v1, blog date, or venue date if no preprint). See "Year and era rules" |
| `system_type` | enum | yes | `recommendation`, `search`, `ads`, `training_infrastructure`, `reference_architecture`, `research` |
| `evidence_level` | enum | yes | `production_described` (source says it is deployed), `open_source_reference` (code released, not a live-system guarantee), `research_only` (not described as deployed) |
| `summary` | string | yes | 1-3 factual sentences |
| `paradigms` | list of enum | yes | `two-tower`, `dlrm`, `sequential-transformer`, `generative-retrieval`, `semantic-id`, `llm-based`, `foundation-model`, `graph-neural-network`, `random-walk`, `attention-ctr`, `learning-to-rank`, `gbdt`, `item-cf`, `embedding-based-retrieval`, `multi-task`, `online-training`, `rl-alignment` |
| `stages` | list | yes | Items: `stage` (`retrieval`, `pre-rank`, `rank`, `re-rank`, `single-stage`, `other`), `model_family`, `details` |
| `id_tokenization` | map | yes | `approach`, `details` - how items/users are represented (ID embeddings, Semantic IDs, ...) |
| `features_signals` | list of strings | yes | Features and real-time signals the source names |
| `training` | map | yes | `mode` (offline / online / ...), `objectives` (list), `notes` |
| `serving_infra` | string or null | yes | Serving / infra notes |
| `scale` | list | yes | Items: `metric`, `value`, `note`. Only numbers stated by the source |
| `results_reported` | string or null | yes | Reported outcome, with attribution |
| `caveats` | list of strings | yes | Anything a reader could misread (e.g. not production, unnamed platform) |
| `unknown_fields` | list of strings | yes | Things the sources do not say |
| `sources` | list (>= 1) | yes | Items: `title`, `url` (https), `type` (`paper`, `engineering_blog`, `documentation`, `source_code`, `press`) |
| `code` | map | yes (added round 6) | Open-source code status: `status`, `checked_on`, `repos`, optional `note`. See below |


## Draft-only fields
Cards in `data/drafts/` carry `needs_fulltext: true` and `fulltext_note` (which paper PDF is needed). They are not built or published.


## Full-text provenance (added round 3)
Use the public source URL and section, page, figure or table locators for full-text provenance. Draft upgrades can set `needs_fulltext: false` and use `fulltext: {pdf_url, sections_read, verified_on}`. If updating a legacy `local_pdf` field, use a brief description of how the text was read. These fields are optional and `build.py` does not validate them.

## Code field (added round 6)
```yaml
code:
  status: official_full | official_partial | third_party_only | none
  checked_on: '2026-10-30'
  repos:            # empty list when status is none
  - url: https://github.com/...   # must exist; verified by HTTP 200 on the check date
    owner: who publishes it
    official: true | false
    note: what it contains and what it lacks
  note: optional, used when status is none
```
Status definitions:
- `official_full`: the paper's authors or the company released code implementing the paper's main model or system. Production data, weights and surrounding infrastructure may be absent; the note says what is missing.
- `official_partial`: official but incomplete. Only one component, a framework or reference implementation by the company, a related-but-different release, or a deliberately minimal or snapshot version.
- `third_party_only`: no official code found; only community reimplementations exist. One representative repo is listed with `official: false`.
- `none`: no official code and no notable third-party implementation found. This records a search result (paper text, company GitHub organisation, GitHub and web search), not proof that no code exists.

Validation (`build.py`): `official_*` needs at least one repo with `official: true`; `third_party_only` needs repos that are all `official: false`; `none` has no repos; every repo needs an https://github.com URL, owner, note and a boolean `official`.

The home page chip "Has official code" selects `official_full` plus `official_partial`. Third-party-only cards do not count as having code.

## Year and era rules (added round 7)

**`year`** is the year of first public disclosure of the system: arXiv v1 date, engineering-blog date, or the venue date when there is no preprint. It is not the venue year and not the deployment year. The id suffix is a stable slug and may differ from `year`.

New required fields (all validated by `build.py`):

| Field | Type | Meaning |
|---|---|---|
| `first_public` | string `YYYY-MM` | Month of first public disclosure; its year must equal `year` |
| `venue` | string or null | Formal venue of the published version, e.g. `KDD 2018`; null when preprint/blog only |
| `venue_year` | int or null | Year of that venue; null iff `venue` is null |
| `published_version_checked` | bool or null | true = card numbers checked against the published full text; false = published version exists but was not readable (card based on arXiv); null iff `venue` is null |
| `primary_source` | URL | Must equal one `sources[].url`: prefer the publication link. If it does not resolve, link the checked author manuscript, cite the venue record separately and explain the discrepancy in `version_note`. For other systems link the current preprint, blog or repository |
| `era` | `classic` / `deep` / `generative` | Dominant modelling paradigm, see below |
| `tldr` | string | One plain-English sentence (<= 200 chars) shown at the top of the card page and on home cards. Must restate only facts already in `summary` / `results_reported`; no new claims |
| `era_reason` | string | One line justifying `era` |

Optional: `deployed_year` (int; only when a source states it), `version_note` (string; shown with caveats, e.g. withdrawn or removed arXiv versions).

**Era definitions** (by dominant paradigm; year is only a sanity bound: classic <= 2017, deep >= 2016, generative >= 2023):

- `classic`: CF / MF, linear, GLM, FTRL, GBDT pipelines, non-learned graph walks.
- `deep`: central model is a discriminative neural network (embedding+MLP, attention-CTR, two-tower, GNN, multi-task, sequence transformer as encoder/feature), including 2023+ systems that did not change paradigm.
- `generative`: autoregressive / generative recommendation (semantic IDs, next-action tokens), LLM-based, or scaling-law / foundation-model scale as the central claim.

Withdrawn sources: cards whose source was withdrawn by its authors move to `data/withdrawn/` and are not built.

## Update signals (added round 8)

| field | type | rule |
|---|---|---|
| `added_on` | quoted `YYYY-MM-DD` | required; day the card was first published on RecArch. Shown on the card page, drives "Added" events |
| `last_verified` | quoted `YYYY-MM-DD` | required; last day the card was checked against its sources; must be >= `added_on`. Shown on the card page, used as sitemap `lastmod` and JSON-LD `dateModified` |
| `updates` | optional list of `{date, note}` | one entry per material change after publishing (correction, re-verification against the published PDF). Each becomes an "Updated" event in the home strip, `/changelog/` and `/feed.xml` |

Backfill note: rounds 1-7 had no dates on cards, so `added_on` for the 62 existing cards is an approximation (2026-10-29 or 2026-10-30, by build round). From now on set it when the card is created and add an `updates` entry for every later edit.

`data/site.yaml` defines newsletter settings and dated site-level events. An event may list `topics` by slug and `cards` by active card ID. The latest linked event within the carousel window appears on the home page with links in the current language. Each newsletter issue lives in `data/newsletter/<slug>.yaml`.

## Home taxonomy (`data/taxonomy.yaml`)
Home filters show six paradigm *families* instead of the 17 raw tags; the raw tags and evidence levels live in a collapsed "More filters" panel. `taxonomy.yaml` maps every paradigm tag to exactly one family and every pipeline stage to exactly one stage group; `build.py` fails if a tag or stage is unmapped, mapped twice, or unknown. When adding a paradigm tag, add it to `PARADIGMS` in `build.py`, here, and to a family.
`random-walk` = random-walk / personalized-PageRank systems with no learned GNN (Pixie, Twitter WTF). `graph-neural-network` is only for learned GNNs (PinSage, LiGNN, OmniSage).

## Citations (`data/citations.json`)

`{card_id: {count, source: "Semantic Scholar"|"OpenAlex", source_url, fetched_on, matched_title, matched_year, ids, papers, note?, note_zh?, ignored_other_papers?, shared_papers?}}`. No entry = no paper counted; the page shows nothing. `build.py` rejects unknown card ids or malformed entries.

`count` is the total for the whole system and is what the card shows and what admission checks use. `papers` is required and uniform: `[{name, count, source, source_url, matched_title, matched_year, ids}]`. A card with `versions` has one row per version, named like the version, and `count` is the sum of those rows. Every other card has one row and `count` equals that row. A Semantic Scholar record is counted once per card, so two versions that resolve to the same record never double count; the version whose paper was already counted is listed in `shared_papers`. `source`, `source_url`, `matched_title` and `matched_year` at the top level describe the presented version. `build.py` fails when `count` is not the sum of `papers` or when a merged card lacks a row for one of its versions. On a merged card each version links to its count source. See `docs/admission.md` section 4.

`scripts/citations.py` first checks Semantic Scholar and uses OpenAlex when no count is available. An explicit zero is a valid count. The two indexes are never added together for the same paper. When separate Semantic Scholar records cover the same publication and preprint, `note` and `note_zh` explain the sum and potential overlap. A failed lookup keeps the previous count and its date. Without a complete record, omit the new total.

## Diagrams (`data/diagrams/<id>.yaml`)

```yaml
alt: "text alternative (required)"
caption: {fig: "Fig. 3", work: "Paper title (Venue Year)", url: "<must equal one of the card's sources[].url>", note: "optional: what is not drawn"}
columns:                       # left to right: inputs -> core module(s) -> outputs
  - label: Inputs
    boxes:
      - {id: a, kind: input|module|output, text: ["Bold title", "small description", ...]}
edges: [[a, b], ...]           # arrows; same column = vertical arrow
```
Boxes in a column stack top to bottom; the SVG is at least 640px wide and scrolls horizontally on phones. Always our own redraw; never copy the paper's artwork.

## Site settings for the home carousel (`data/site.yaml`)

`carousel_size: 6`, `carousel_window_days: 7`. Selection: activity date = max(`added_on`, latest `updates[].date`); cards active within the window come first (newest first; ties: updated before added, then id descending), the rest backfill by most recent activity until `carousel_size`.

## Card layout v2 (default for all cards)

Every card page uses the v2 layout. Section order: header, key facts, architecture (only when the card has a diagram under `data/diagrams/`, otherwise the block and its TOC link are skipped), how it works, results, subscribe, technical details (collapsed), limitations (only when the card has limits), sources, history. There is no per-card switch. `build.py` fails if a card is missing one of these fields:

- `core_idea`: one short line, no parentheses.
- `deployed_in`: product or surface.
- `scale_short`: one short scale statement taken from `scale` or `results_reported`.
- `key_result`: one online A/B or production result. With no online result, the strongest offline result labelled "Offline:". With none, say what is reported, for example "No metrics reported".
- `results_table`: lists `online`, `offline` and `other` of rows with `setting`, `method`, `metric`, `result`, `versus`. `other` holds reported results whose type the source does not state and renders as "Reported, type not stated". An optional `note` renders as a paragraph after the table. A card needs at least one row or a `note`.

Number checks run in `build.py`. Every number in `key_result` and in `results_table` must appear in `results_reported`. Every number in `core_idea`, `deployed_in` and `scale_short` must appear in the card's own `results_reported`, `summary`, `surface`, `tldr` or `scale`. Digits inside names count as numbers, so use a generic method name such as "The proposed model" when the real name contains digits and the digits are not in `results_reported`.

## Status (added 2026-10-30, owner decision)

`status`: `active` (default when absent), `superseded` or `retired`. Validated by `build.py`.

| field | type | rule |
|---|---|---|
| `status` | `active` / `superseded` / `retired` | optional; absent means `active` |
| `status_date` | quoted `YYYY-MM-DD` | required when not active; between `added_on` and today |
| `status_reason` | string | required when not active; shown to readers on the card page, so keep it factual and without parentheses |
| `superseded_by` | card id | required when `superseded`; must be an existing card |

Meaning. `retired`: the card no longer meets the admission standard (`docs/admission.md`). `superseded`: the card was merged into another card, one card per system lineage; `superseded_by` is that card.

Behaviour (owner decision 2026-10-31: non-active cards are not published at all). A `retired` or `superseded` card keeps its YAML file forever, and the status checks and admission rules still run on it, but `build.py` publishes nothing about it, in either language:

- No page is built at `/systems/<id>/` (no redirect stub either), no archive list on the home page, no status event in the changelog, feed, home "Latest updates" or carousel, and no entry in `data/systems.json`, compare, topics, newsletter issue pages or the sitemap. Nothing links to its old URL. `tests/retired.test.js` asserts all of this.
- `status_reason`, `status_date` and `superseded_by` are rejected on an active card. `superseded_by` may not point at the card itself.

Lane note. Scheduling lanes use the venue year, and `year` stays the year of first public disclosure. A paper first posted in 2025 and published at a 2026 venue is scheduled in the 2026 lane and its card still shows 2025. See `docs/admission.md`.


## Versions (added 2026-10-30, owner decision: one system = one card)

A card for a system with several published versions presents one version in all main fields (the latest by default; the owner may designate another) and lists the other versions only as sources and in a version list. Two optional fields, valid on every card, both present or both absent. A single-version card writes neither.

| field | type | rule |
|---|---|---|
| `version` | string | name of the version this card presents; must equal one `versions[].name` |
| `versions` | list, at least 2, oldest first | items: `name`, `first_public` (`YYYY-MM`), `source` (must equal one `sources[].url`), `note` (one factual line, no new numbers), optional `venue` for a verified formal publication |

`build.py` checks: `version` equals the `name` of one `versions` item; the list is sorted by `first_public`; the first item's `first_public` equals the card's `first_public` (so `year` is the first public year of the whole lineage); `primary_source` equals the presented version's `source`.

Rendering: a "Presents <version>, latest of N versions" badge (or "Presents <version>, one of N versions, latest is <other>" when the presented version is not the newest) under the title, a "Versions" list at the top of the History section, and an "other version" tag on the other versions' sources. The merged card's `version_note` says which version it presents.

When merging cards that have separate published URLs, create the merged card with a new id. Keep the earliest `added_on` and add an `updates` entry. Set every old card to `status: superseded` with `superseded_by`, `status_date` and `status_reason`. When adding a predecessor that never had its own published card, extend the existing card's version history and keep its id and URL. Refresh `data/citations.json` with `scripts/citations.py --only <id>` so each version has a `papers` row and `count` is their sum. See `docs/admission.md` section 4.


## Deployment block (added 2026-10-31)

Every active card has one `deployment:` mapping that records what the sources say about the online test and the cost of running the system. It renders as the "Deployment and cost" table after Results, feeds the compare view, and is part of `data/systems.json`. A field the sources do not state is the exact string `not_reported`. Free text such as "unknown", "n/a", "none" or "not reported" in a field is rejected so that coverage can be counted by machine.

| field | type | rule |
|---|---|---|
| `online_evidence` | enum | `online_numbers` (an A/B or online result with figures), `online_qualitative` (online gains claimed without figures), `deployed_only` (deployment stated, no online result), `no_online_claim` |
| `scenario` | string | required, where it runs: surface, stage and what was served |
| `ab_traffic` | string or `not_reported` | share of traffic, buckets or user counts in the test |
| `ab_duration` | string or `not_reported` | length of the online test |
| `baseline` | string or `not_reported` | what the online test compared against |
| `online_lifts` | list or `not_reported` | items `{metric, value}` for online metrics. State whether a value is an absolute measurement or a lift. Required when `online_numbers`. Use `not_reported` for the other three values. |
| `training_compute` | string or `not_reported` | stated training compute, with its scope |
| `serving_latency` | string or `not_reported` | stated latency, with percentile and conditions when given |
| `serving_qps` | string or `not_reported` | stated throughput |
| `inference_cost` | string or `not_reported` | stated cost or cost change; relative figures say they are relative |
| `hardware` | string or `not_reported` | stated accelerators or machines |
| `notes` | list of strings, optional | caveats such as "benchmark, not production" or "budget, not measured" |
| `fulltext_refs` | list of strings, optional | short passages or section pointers from the full text that back a value; required when a number in the block is not elsewhere on the card |
| `basis` | enum | `full_text` (values checked against the full text of the sources) or `card_content` (values taken from figures already on the card, full text not rechecked) |
| `checked_on` | date | `YYYY-MM-DD`, not in the future |

Rules. Values come only from verified card content or the full text, never from abstracts or snippets written from memory, and never from a guess. The published version is read first. Budgets, benchmarks and relative-only figures are labelled as such in the value or in `notes`. `build.py` (`check_deployment`) checks the keys and enums, the NR marker, the lifts format, that a card with online rows in `results_table` is not `deployed_only` or `no_online_claim`, that every number in the block appears elsewhere on the card or in `fulltext_refs` (which needs `basis: full_text`), and the date. The `unknown_fields` and `caveats` of a card must not say a value is missing when the block reports it.


## Topics (added 2026-10-31)

`data/topics/<slug>.yaml` defines one problem-oriented page at `/topics/<slug>/`, listed on `/topics/`. The page is generated, so the table cannot drift from the cards.

| field | type | rule |
|---|---|---|
| `title` | string | page title |
| `summary` | string | at most 160 characters, used on the index and as meta description |
| `framing` | string or list of strings | paragraphs that state the problem |
| `problem` | string | one sentence for the page hero and the index tile, phrased as the engineer's problem |
| `question` | string | the key question, one sentence ending in a question mark |
| `decisions` | list, at least 3 | items `{when, then, cards}` for the "what to choose when" block; `cards` are member ids that illustrate the advice |
| `members` | list, at least 3 | items `{id, approach}`; `id` is an active card, `approach` is one plain line |
| `differences` | list | items `{heading, text, cards}`; `cards` are member ids |
| `readings` | optional list | items `{title, url, note}` linking public primary sources with a qualitative note. The Chinese file lists the translated notes in the same order. |
| `scope` | optional string | Briefly describe the topic's covered literature and time window. Supply corresponding Chinese text. |

Table columns: System, Approach, Online result with baseline, Serving latency, Hardware. The last three come from the card's `deployment` block. Hand-written text may only use numbers found in the cited cards, and may not contain parentheses; `build.py` (`load_topics`) enforces both. `problem`, `question` and `decisions` follow the same rules, and every card in `decisions` must be a member. The Chinese file mirrors them, with the same card ids in each decision. Each page links its member cards and offers a Compare button for the first three.

The page has a hero, overview, decision guide, timeline, system tiles, comparison table, differences, optional readings and source coverage, related topics and a subscribe box. The four hero stats, era mix and deployment measurements come from the cards. Company marks use letters.


## Bilingual site (added 2026-10-31, owner decision: Chinese by default, English switchable)

Chinese pages live at the site root, English pages mirror them under `/en/`. Each page has a visible 中文 / EN toggle, `hreflang` alternates (`zh-CN`, `en`, `x-default` pointing at the Chinese page), a per-language canonical URL and `<html lang>`. `sitemap.xml` lists published pages in both languages with alternates. The `noindex` 404 pages are excluded. GitHub Pages serves the bilingual root `404.html`. The `en/404.html` file is in English.

English sources are never edited for translation. Chinese text is stored in data, and `build.py` fails when a required Chinese string is missing (set `RECARCH_ALLOW_MISSING_ZH=1` only for a draft build).

| what | where | format |
|---|---|---|
| UI chrome, nav, table headers, client script labels | `data/i18n/ui.txt` | one `key \|\| English \|\| Chinese` per line; `js.` keys go to the browser as `window.RECARCH_L10N`; `{placeholders}` must match |
| Company names | `data/i18n/companies.txt` | same format |
| Card prose | `data/i18n/zh/systems/<id>.txt` | one `path\|text` per line, dotted paths into the card (`summary`, `features_signals.0`, `deployment.scenario`, `results_table.online.2.setting`). `=` keeps the English. Required for every prose field; method, metric, result, versus and setting names of result tables, and lift metrics and values, are optional |
| Diagram text | `data/i18n/zh/diagrams/<id>.txt` | same format: `alt`, `caption.fig`, `caption.note`, `columns.N.label`, `columns.N.boxes.M.text.K` |
| Topic pages | `data/i18n/zh/topics/<slug>.yaml` | same structure as the English topic file; summary at most 100 characters |
| Home events | `title_zh`, `note_zh` in `data/site.yaml` | |
| Newsletter issues | `title_zh`, `summary_zh`, `body_zh`, and `note_zh` on each paper | |

Rules the build enforces on Chinese text: no parentheses, ASCII or full-width; it must contain Chinese characters (or be `=`); every number must appear in the English text it translates, so a translation cannot introduce a figure. Topic prose may use only numbers on the cited cards. Keep bare system names, model names and metric names as in the source. Write magnitudes with 万 and 亿, never English words: billion is 十亿, million is 百万, half a billion is 五亿, hundreds of billions is 数千亿, "20 million" is 两千万, "7.7 million" is 770 万, "1.5 trillion" is 1.5 万亿. The build checks these by value: a Chinese quantity with 万, 亿 or 万亿, in Chinese numerals or digits, must equal a quantity of the English source, and an approximate word such as 数百万 or 数千亿 needs a matching English phrase or a source quantity in its range. A wrong conversion fails the build, and an English word like million or billion left in Chinese prose also fails. Abbreviations such as 20B or 100K stay as in the source. Well-known product and feature names with a standard Chinese name use it, in 「」 when the name is a feature label, for example 「推荐关注」 for Who to follow, 「为你推荐」 for For You and 「继续观看」 for Continue Watching. Paper and system names stay English. Common terms engineers use in English stay English (A/B, QPS, Semantic ID, Transformer). `not_reported` renders as 未报告 in Chinese. Use square brackets in formulas.

Tests: `tests/zh_numbers.test.js` covers the magnitude check, good conversions pass and wrong ones fail. `tests/i18n.test.js` checks that every Chinese page has an English twin, toggles resolve, hreflang, canonical and lang are right, no internal link or anchor is broken in either language, links stay in the page's language, no UI string is left in English on Chinese pages, the sitemap and 404 pages, and that `app.js` and `compare.js` show Chinese labels. Run it with the same `SITE_URL` as the build.
