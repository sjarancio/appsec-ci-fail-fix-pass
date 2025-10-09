# AppSec CI: **Fail → Fix → Pass** with CodeQL (SAST) + Dependency Review (SCA)

Repo that **blocks risky PRs** on ≥ High severity findings and **passes** after remediation. Built to demonstrate solution design, CI wiring, and developer-friendly guardrails.

## Why this matters (SE POV)
Security that **developers actually use** must be:
- **Automatic** (runs on every PR/push),
- **Actionable** (clear failure reasons + suggested fixes),
- **Enforceable** (branch protection/rulesets),
- **Low-friction** (no special local steps).

This repo shows exactly that, end-to-end. 

---

## Stack
- **GitHub Advanced Security – CodeQL (SAST, Advanced setup)**  
  `.github/workflows/codeql.yml` with an extra step to **fail the job** on High/Critical.
- **GitHub Actions – Dependency Review Action (SCA)**  
  `.github/workflows/dependency-review.yml` with `fail-on-severity: high`.
- **Dependabot Alerts** enabled (Supply Chain visibility).
- **Branch Ruleset** requiring **CodeQL results + SCA status checks** before merging to `master`.

---

## Demo Scenario (Fail → Fix → Pass)
1. **Fail**  
   - Introduce unsafe **`pickle.loads(...)`** on user input (CWE-502) and pin **`PyYAML==5.3.1`** (known CVEs).  
   - **Result:** PR checks **fail** (CodeQL critical + SCA high).
2. **Fix**  
   - Replace with **`json.loads(...)`** and bump **`PyYAML==6.0.2`**.  
   - **Result:** PR checks **pass**; CodeQL alerts **closed**.
3. **Enforce**  
   - Ruleset requires code scanning results + status checks to pass → **no risky merges** to `master`.

---

## Key Files
- **SAST:** [`./.github/workflows/codeql.yml`](./.github/workflows/codeql.yml)  
  Advanced setup + final step that queries Code Scanning Alerts API and **fails the job** if ≥ High remain on the PR commit.
- **SCA:** [`./.github/workflows/dependency-review.yml`](./.github/workflows/dependency-review.yml)  
  `fail-on-severity: high` + `comment-summary-in-pr: true`.
- **Docs:** [`./docs/Design.md`](./docs/Design.md) – one-pager.  
- **Screenshots:** [`./docs/screens/`](./docs/screens/) – fail/pass evidence.

---

## What this demonstrates about me (hire-me bullets)
- **Solution Design:** Chose the **minimal** stack that still creates real guardrails and a great DX.  
- **CI Integration:** Implemented SAST + SCA as **merge gates**, not FYI dashboards.  
- **Policy as Code:** Codified severity thresholds + rulesets (repeatable, reviewable).  
- **Developer Experience:** Alerts map to **clear fixes** (jsonify, version bump), keeping feedback loops short.  
- **Enablement Mindset:** Left the repo with **re-run instructions** and **extensibility** notes teams can adopt quickly.

---

## Re-Run the Demo (5 min)
```bash
# create failing branch
git checkout -b demo/fail

# (re)introduce the unsafe route and vulnerable dep
# hello.py : add pickle-based /echo route
# requirements.txt : set PyYAML==5.3.1
git add -A && git commit -m "demo: reintroduce pickle + PyYAML 5.3.1"
git push -u origin demo/fail

# open PR (demo/fail -> master) -> checks should FAIL

# apply fixes on same branch
# hello.py : switch to json.loads/jsonify
# requirements.txt : bump to PyYAML==6.0.2
git add -A && git commit -m "fix: replace pickle with json; bump PyYAML to 6.0.2"
git push

# PR checks should PASS -> merge
