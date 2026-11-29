# Source registry and acquisition rules
Version 1.0 · links/selected descriptions reviewed 2026-11-29. This is a curated starting index, not a downloaded or cleared corpus. Recheck the relevant page and exact rights before use.

## A. Primary gospel and curriculum references
| ID | Source | Use | Rights posture |
|---|---|---|---|
| LDS-01 | [Scriptures, Gospel Library](https://www.churchofjesuschrist.org/study/scriptures?lang=eng) | Canonical references, context and passage verification | Read/link; no bulk republication assumed |
| LDS-02 | [General Conference](https://www.churchofjesuschrist.org/study/general-conference?lang=eng) | Verify talk title, speaker, date, context, cited passages | Read/link; text republication requires rights review |
| LDS-03 | [Come, Follow Me manuals](https://www.churchofjesuschrist.org/study/come-follow-me?lang=eng) | Official weekly dates, readings, themes and curriculum links; 2026 Old Testament and 2027 New Testament listed | Record minimal factual metadata and link; do not copy lesson texts |
| LDS-04 | [Learning and Teaching the Gospel of Jesus Christ](https://www.churchofjesuschrist.org/study/manual/gospel-topics/teaching-the-gospel-study-guide?lang=eng) | Ground teacher resources in Christlike teaching | Read/link |
| LDS-05 | [General Handbook, chapter 17](https://www.churchofjesuschrist.org/study/manual/general-handbook/17-teaching-the-gospel?lang=eng) | Teaching context, diligent learning, appropriate supplementary resources | Read/link |
| LDS-06 | [Ideas for Learning and Teaching from General Conference](https://www.churchofjesuschrist.org/study/manual/ideas-for-learning-and-teaching-from-general-conference/ideas-for-learning-and-teaching-from-general-conference?lang=eng) | Study invitations, promises, Christ-centered teaching | Read/link |
| LDS-07 | [2027 curriculum announcement](https://newsroom.churchofjesuschrist.org/article/2027-curriculum-for-latter-day-saints-is-the-new-testament) | Confirms New Testament as 2027 curriculum; still verify individual weekly lessons | Read/link |

LDS-01 and LDS-02 are canonical navigation starting points; verify the exact linked passage/talk on each project. No link is a blanket endorsement or permission.

## B. Computational and scholarly resources
### BYU-01 — Scripture Citation Index
- Publisher/creators: Richard C. Galbraith and Stephen W. Liddle.
- URL: https://scriptures.byu.edu/
- Purpose: navigate between scriptural references and teachings; a promising source for citation graphs and conference-linked visuals.
- Status: site available for reference; rights reserved. No verified public API, bulk export permission or open data license established for this project. Do not treat mobile database availability as authorization.
- Next action: ask maintainers about sanctioned CSV/JSON/SQLite access or API, coverage, citation definitions, updates, permitted derived visualizations and required attribution. Confirm current contact on the site. Do not send automatically.

### BYU-02 — General Conference Footnotes Database
- Publisher: BYU Office of Digital Humanities.
- Repository: https://github.com/BYU-ODH/general-conference-footnotes-db
- Research context: https://rsc.byu.edu/vol-24-no-2-2023/how-beautiful-are-feet
- Repo README reviewed: TSV through April 2026; one row per footnote. Fields: id, decade, year, title, is_apostle, context, footnote_text, is_scripture, length. No dedicated speaker column in that listed schema. Verify actual header, first and last years, completeness and license at chosen commit. Do not assume October 2026 coverage.
- License: repository contains LICENSE; inspect it at pinned revision. Even if permissively licensed, embedded Church quotations/context may be separately protected. Public redistribution and derived graphics require rights assessment.
- Key limitation: footnotes are not all scripture mentions; one footnote may reference multiple verses, ranges or books. The boolean is not a verse-level citation index. Define counting rules before analysis.
- Acquire only when rights/terms permit, record git commit, raw file checksum, row count and retrieval date. Do not commit raw copyrighted text to a public repo.

### Future candidates (not vetted)
Public-domain historical documents and editions, Church statistical reports, original manual passage mappings, scholarly biblical maps, open historical geography and official conference metadata. For each, confirm provenance, edition, geographic uncertainty and license. Do not assume modern scripture editions are public domain.

## C. Rights and editorial reference
- [Church Terms of Use](https://www.churchofjesuschrist.org/learn/legal/terms-of-use/go?lang=eng): personal and calling-related use is distinct from public website reuse. Restrictions and exceptions vary by content; review before publication.
- [Church permissions portal](https://permissions.churchofjesuschrist.org/): check or request permission; verify contact details there.
- [General Handbook, chapter 38](https://www.churchofjesuschrist.org/study/manual/general-handbook/38-church-policies-and-guidelines?lang=eng): copyright and use guidance.
- [Use of Online Resources in Church Callings](https://www.churchofjesuschrist.org/tools/help/use-of-online-resources-in-church-callings?lang=eng): useful context for disclaimers and rights; this independent project is not an official calling resource.
- [Visual Capitalist FAQ](https://www.visualcapitalist.com/frequently-asked-questions/): editorial data sourcing and design inspiration only; no assumption of reuse rights.
- [Our World in Data FAQ](https://ourworldindata.org/faqs): source transparency and editorial methodology inspiration.

## D. Source record template
```yaml
source_id: UNIQUE-ID
publisher:
title:
url:
accessed_on: YYYY-MM-DD
version_or_commit:
coverage:
unit_of_analysis:
license_url:
rights_status: unknown # unknown | reference-only | permission-pending | cleared-for-specific-use | rejected
permitted_uses:
restrictions:
required_attribution:
permission_evidence_location:
limitations:
verification_notes:
```

A source can be accurate but restricted, or openly licensed but methodologically weak. Track both separately. For each claim use exact passage/talk or dataset row/analysis output, rather than this registry alone. Record written permissions in a private folder and summarize scope in the registry. This is a project policy, not legal advice.
