# Reusable publication templates
Version 1.0 · 2026-11-29

## A. Weekly study brief
```
Curriculum year / week dates:
Official lesson title and URL:
Assigned passages:
Gospel principle / learning objective:
3–5 possible visual stories:
For each: primary sources, visual type, teaching use, data availability, rights and effort.
Recommended one:
Study passages to read personally:
First small step:
Unresolved questions:
```
Verify actual week dates rather than guessing. Weekly home study does not imply Sunday School meets that week. No obligation to publish on a weekly cadence.

## B. Infographic production brief
```
ID / working title:
Status: proposed
Primary audience:
One-sentence takeaway:
Source passages/talks/datasets:
Claim ledger reference:
Method / limitations:
Visual form and layout:
Labels and annotations (exact values only if verified):
Source strip:
Discussion question(s):
Article context:
Asset plan (web / 16:9 / print):
Alt text:
Rights status:
Review and approval:
```

## C. Content frontmatter draft
Historical illustrative schema only; do not implement this as a second schema. The actual contract is website/src/content.config.ts; see docs/PUBLISHING_WORKFLOW.md. Explicitly set draft: true for new work and keep uncleared assets outside the public repository and website/public/.
```yaml
title: ''
slug: ''
subtitle: ''
status: draft
publishedAt: null
updatedAt: null
category: scriptures
tags: []
curriculum:
  year: null
  weekStart: null
  weekEnd: null
  lessonUrl: null
  readings: []
hero:
  path: null
  alt: ''
assets: []
scriptureRefs: []
conferenceRefs: []
sources: []
methodology: ''
limitations: ''
questions: []
rightsStatus: unknown
reviewedByOwner: false
```
Use body sections: takeaway, what the graphic shows, scripture context, how to use in a lesson, sources/method. Drafts and synthetic examples must not appear publicly by default. Only include publication date after real publication and only list assets that exist.

## D. Source request draft (review before sending)
Subject: Scripture Citation Index — free gospel visualization project

Hello Scripture Citation Index team,

I am developing Visual Saints, an independent, entirely free project to help individuals and teachers understand the scriptures and teachings of latter-day prophets through original visualizations. There will be no advertisements, paywalls or commercial objectives.

I would love to build on your work rather than duplicate it. Is there a sanctioned API or structured export of your citation index that I could access? Would you permit using the citation data to create publicly accessible, noncommercial derived graphics, and if so, what attribution, redistribution limits or other terms would apply?

I would also appreciate details on coverage, citation definitions, and update frequency. I would link to your original project and would not redistribute the raw database or copyrighted talk text without explicit permission.

Thank you for your time and for making gospel study more accessible.

## E. Session handoff
```
Date:
Study question / session objective:
Verified sources consulted:
Completed (with paths or links if available):
Decisions (confirmed vs proposed):
What remains unverified:
Rights / technical blockers:
Next small step:
State file changes:
```
