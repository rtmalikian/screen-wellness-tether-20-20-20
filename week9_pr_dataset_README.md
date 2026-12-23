# Week 9 PR dataset

`week9_pr_dataset.csv` — 275 rows, one per pull request authored by
rtmalikian, extracted 9 December 2026 from the GitHub REST API search
endpoint (`author:rtmalikian type:pr`, three pages of 100/100/75).

Columns: number, repository, title, state, merged (true/false), created_at,
closed_at, merged_at, url.

SHA-256: 87a857f0a3acbfe3d1641d2a33cac00fb8692b74d67edec84f0a8aeace260e94

Source snapshots: `search_all_count.json` (total_count 275),
`search_all_p1.json`, `search_all_p2.json`, `search_all_p3.json`.

Tether repository evidence (separate files): `repo_tether.json`,
`readme_tether.json` / `readme_tether.md`, `issues_tether.json`,
`prs_tether.json` (total_count 0), `commits_tether.json` (6 commits),
`repos_p1.json` / `repos_p2.json` (repository listing used to locate Tether).
