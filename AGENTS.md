# ShowcaseRepo maintenance policy

This is a **curated, public professional portfolio**. The goal is to present approved healthcare systems work alongside an intentionally selected technical inventory.

## Approval before inclusion

- `SHOWCASE_PROJECTS.yml` is the only authoritative list of projects approved for public inclusion.
- A newly discovered or newly created repository is **not** approved automatically, even if it belongs to the same GitHub account, has a public visibility setting, or shares a name with an existing project.
- Maintain the currently approved set unless the repository owner explicitly authorizes an addition or removal.
- Approval of a project for the full inventory does not automatically make it a featured project. Feature selection must be editorially appropriate.
- If a project is not on the allowlist, **do not mention its name, describe it, link to it, or count it** in any Showcase document. Do not publish a denial list.
- Do not disclose the number or identity of other repositories in the owner's account.

## Where the policy applies

Apply these rules to the main `README.md`, `PROJECT_INVENTORY.md`, every category `*/README.md`, tables, summaries and any project-count statistics or generated portfolio material.

## What approval permits

- Approved repositories may be listed even if they are private. Clearly label private links as permission-restricted.
- For featured work, summarize the organizational problem, relevant design choices, documented approach, maturity and evidence limitations.
- Preserve upstream software attribution and differentiate planned features, code, passing tests, real deployments and verified outcomes.
- Keep publication-sensitive information out of the public Showcase, including credentials, real patient data and confidential institutional or client evidence.

## Updates and verification

1. Review the existing allowlist before editing.
2. Get explicit owner approval **before** adding a repository to the allowlist or removing one.
3. Make approved changes to the allowlist, inventory, featured portfolio and category indexes together.
4. Count only approved project repositories; exclude the ShowcaseRepo index from project counts.
5. Keep README/inventory category labels, links, visibility labels, date-qualified statuses and counts consistent.
6. Run `python3 scripts/validate_showcase.py` before committing.
7. The automated workflow checks for unauthorized GitHub repository links, missing approved inventory entries and inconsistent counts. It **does not** prove owner approval of an allowlist edit. Owner review remains required.

Do not replace this approval rule with GitHub account discovery or an automatically generated all-repositories inventory.
