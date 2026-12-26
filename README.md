<p align="center">
  <img src="assets/tubemind.png" alt="TubeMind - YouTube intelligence &amp; agent skills" width="100%">
</p>

# TubeMind

**YouTube intelligence & agent skills.**

A YouTube content toolkit that scores what it produces. Not a generator
that hands you a script - a set of skills that hand you a draft, the
scores that say where it is weak, and the one thing to fix next.

Built by [Serayu Digital](https://serayudigital.com/).

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/serayudigital)

---

## What makes it different

3 things, and they are the reason this exists rather than another prompt
collection.

### Brand Memory

11 files in `shared/brand-memory/` hold who you are, who you talk to,
what you sell, what you may not claim, and what your good videos looked
like.

Every skill reads them. The result is that no skill ever asks "who is
this channel for?" twice, and that a title and the script under it sound
like the same person.

### The Intelligence Layer

Content is scored on **7 independent dimensions** - Packaging, Content,
Retention, Engagement, Search, Brand, Conversion - each broken into
weighted components.

Every score comes with the weakest component named, a concrete fix for
it, and a revised version of that one component. Not a total number and
a shrug.

The criteria live in `intelligence/scoring/dimensions.json` and you can
edit them. The score is only as good as the criteria behind it.

Around that sit 5 more specs, one per layer - `intelligence/hooks/`,
`intelligence/retention/`, `intelligence/seo/`, `intelligence/trends/`
and `intelligence/performance/`. Each one holds the reasoning for a
decision a skill has to make: what kind of hook this video needs, what
holds a viewer past the opening, where the searchable words have to go,
how a trend decays, and what a share actually means compared to a like.

### It reads your own numbers back

2 tools take the tables you fill in by hand and give them back as a
decision. `analytics.py` reads your video metrics - views, CTR, average
view duration, engagement - and answers which format earns the most per
view, which lever your content is not pulling, and whether a higher
packaging score actually paid off **for you**. `trend_analyzer.py`
ranks the trends you collected against crowding, freshness, momentum
and pillar fit, and names the one worth making.

Neither has a benchmark in it, because there is no published benchmark
for a good CTR in your niche. Both compare your rows to each other and
tell you when the sample is too small to conclude anything.

### The Quality Control Pipeline

7 stages, every time: Input & Context, Research, Generation, Scoring,
Optimization, Validation, Final Output.

The stages with a tool behind them use the tool. The scoring stage is
not optional and the validation stage can fail a draft.

---

## Install

```bash
/plugin marketplace add serayudigital/tubemind
/plugin install tubemind@serayu-mind
```

Or clone and point Claude Code at it:

```bash
git clone https://github.com/serayudigital/tubemind
```

Then set up your brand memory - ten minutes, and it is the difference
between content you film and content you rewrite:

```
shared/brand-memory/identity.md
shared/brand-memory/voice.md
shared/brand-memory/audience.md
shared/brand-memory/positioning.md
shared/brand-memory/products.md
shared/brand-memory/competitors.md
shared/brand-memory/content-pillars.md
shared/brand-memory/visual-guidelines.md
shared/brand-memory/prohibited-claims.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/examples/rejected-content.md
```

Every field is a `{{placeholder}}` until you fill it. An unfilled file
is treated as unset rather than guessed at.

---

## The skills

24 skills: one orchestrator, 23 specialists.

### The orchestrator

| Skill | What it does |
| --- | --- |
| `yt-core` | Routes any request to the right specialist, holds the shared context, runs the QC pipeline |

### Content

| Skill | What it does |
| --- | --- |
| `yt-video` | Long-form script: packaging first, opening, chapters, payoff |
| `yt-short` | Shorts script with a first-second hook and a loop ending |
| `yt-title` | Title and thumbnail text as one packaging promise, scored |
| `yt-description` | Description, chapters and disclosure, linted |
| `yt-repurpose` | 1 piece of content into the other formats, without repeating itself |
| `yt-visual` | Thumbnail art direction, shot list, on-screen text spec |

### Strategy and research

| Skill | What it does |
| --- | --- |
| `yt-plan` | Upload plan with a working title and a reason for every slot |
| `yt-series` | Series promise, episode order and playlist path |
| `yt-viral` | Research from your own collected videos, ranked by outlier multiple |
| `yt-trend` | The trend types, how fast each decays, and whether to jump on one |
| `yt-competitor` | The channels your audience actually treats as alternatives, and the gap you can use |

### Engagement

| Skill | What it does |
| --- | --- |
| `yt-comment` | Pinned comments and replies that read like a person wrote them |
| `yt-community` | Community posts and polls that research the next video |
| `yt-live` | LIVE rundown with an opening loop and a replay plan |
| `yt-collab` | Collaborations and guests, with honest expectations |

### Brand and optimization

| Skill | What it does |
| --- | --- |
| `yt-human` | The AI-fingerprint pass - rhythm, structure, and stock phrases |
| `yt-channel` | Channel page audit against a weighted rubric |
| `yt-brand` | Brand identity and voice consistency |
| `yt-search` | YouTube search optimization in the viewer's words |
| `yt-conversion` | Video-to-offer path, priced and disclosed honestly |
| `yt-audit` | Performance and packaging diagnosis, ranked repairs |
| `yt-analytics` | Your numbers in, one recommendation out |
| `yt-experiment` | A/B testing titles, thumbnails and formats, honestly |

---

## The tools

All local, all Python, no network, no API key. They run on your machine
and the data never leaves it.

```bash
# the seven-dimension score
python3 tools/content_scorer.py draft.txt --type long --keywords "term one,term two"

# titles and opening lines, ranked
python3 tools/hookscore.py titles.txt

# the description checks, chapters included
python3 tools/caption_linter.py description.txt

# the AI-fingerprint pass
python3 tools/humanizer.py script.txt
python3 tools/detector.py script.txt

# the timed beat sheet
python3 tools/beats.py script.txt --target 600

# the ranked research file
python3 tools/swipe.py captured.tsv

# your own video metrics, read back
python3 tools/analytics.py videos.tsv

# the trends you collected, ranked
python3 tools/trend_analyzer.py trends.tsv --pillars "education,systems"
```

`content_scorer.py` exits non-zero when a draft trips a FAIL override -
an unfilled placeholder, a prohibited claim, an off-limits word. That
makes it usable as a gate, not just a report.

---

## Tests

```bash
python tests/test_tools.py
```

62 tests over the 9 tools and the pack itself: every tool runs, every
skill's frontmatter parses, every `tools/` path a skill names exists,
every `intelligence/` layer has a spec, and the FAIL overrides actually
fail. No dependencies beyond the standard library.

---

## What this will not do

Being straight about the edges matters more than the feature list.

- **It does not predict performance.** Every score estimates quality
  against written criteria. The tools are checklists with weights: they
  are good at killing weak titles and scripts, and they cannot tell you
  which of two good titles wins. Nothing that reads text can, because
  that is decided by your face, your edit, your thumbnail, and who
  YouTube shows it to.
- **It does not fabricate.** No invented metrics, clients, revenue, or
  credentials under your name. Not even as a placeholder that looks
  plausible. If a number is needed and you did not supply it, the draft
  ships with `{{your number}}` in it and a flag.
- **It does not scrape YouTube.** No scraping, no automation, no access
  to a private account. The research skills work from videos you collect
  yourself.
- **It does not upload.** It produces drafts, scripts and scores. You
  film, edit, and upload.
- **It does not promise a result.** It measures, and it tells you what
  it measured.

---

## Repository layout

```
serayudigital/tubemind/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── assets/                      images used by this README
├── skills/                      23 specialists + yt-core as the orchestrator
│   ├── yt-core/                 the orchestrator
│   ├── yt-video/  yt-short/  yt-title/  yt-description/
│   ├── yt-viral/  yt-plan/   yt-human/  yt-channel/
│   ├── yt-comment/ yt-community/ yt-live/ yt-repurpose/ yt-audit/
│   └── yt-competitor/ yt-trend/ yt-search/ yt-brand/ yt-visual/
│       yt-collab/ yt-series/ yt-conversion/ yt-experiment/ yt-analytics/
├── intelligence/
│   ├── scoring/                 the scoring spec, editable
│   ├── hooks/                   what kind of hook this video needs
│   ├── retention/               what holds a viewer
│   ├── seo/                     where the searchable words go
│   ├── trends/                  what a trend is and how it decays
│   └── performance/             what each metric actually means
├── shared/
│   ├── brand-memory/            11 files, yours to fill
│   ├── knowledge/               title formulas, AI-slop lexicon, channel rubric
│   ├── guidelines/              platform facts and the writing rules
│   ├── templates/               brief, receipt, title bank
│   └── state/                   runtime output: swipe, plan, log
├── tools/                       9 Python tools
├── tests/                       one suite, every tool and every skill
└── LICENSE
```

---

## License

MIT. See [LICENSE](LICENSE).

> Developed by Serayu Digital
> Smarter Agents. Better Social Media.
