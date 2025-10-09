# Design One-Pager — AppSec CI: **Fail → Fix → Pass**

## Objective
Prevent risky code from merging by **failing PRs** on **≥ High severity** findings (SAST + SCA) while keeping feedback fast and actionable.

## Solution Overview
**Triggers:** `push`, `pull_request`, weekly `schedule`  
**Gates:** CodeQL (SAST) and Dependency Review (SCA) as **required checks** via Ruleset

Developer PR ─────────────┐
│
GitHub Actions (CI) │
├─ CodeQL (SAST) ──> Code Scanning results ──┐
│ ├──> PR Status: FAIL on ≥ High
└─ Dependency Review (SCA on diff) ──────────┘

Developer fixes (code or version bump) ──> Re-run checks ──> Status: PASS ──> Merge

## Implementation Highlights
- **CodeQL (Advanced) workflow** — `.github/workflows/codeql.yml`  
  - Standard init/analyze steps.  
  - **Extra step** at the end queries Code Scanning Alerts API and **fails the job** if **High/Critical** alerts remain on the PR commit (so the Actions job is visibly red, not just the scanning check).
- **Dependency Review Action (SCA)** — `.github/workflows/dependency-review.yml`  
  - `fail-on-severity: high` enforces SCA as a merge gate.  
  - `comment-summary-in-pr: true` posts a readable summary on the PR.
- **Ruleset on `master`**  
  - **Require status checks to pass**: *Dependency Review (SCA gate)*  
  - **Require code scanning results**: *CodeQL*  
  - (Optional) Require PRs, linear history, block force pushes.
- **Dependabot alerts** enabled for supply-chain visibility.

## Demo Scenario (Fail → Fix → Pass)
1) **Fail**  
   - Add unsafe `pickle.loads(...)` on user input (CWE-502) and pin `PyYAML==5.3.1` (known CVEs).  
   - **Outcome:** PR checks **fail** — CodeQL reports Critical; SCA gate fails on High.
2) **Fix**  
   - Replace with `json.loads(...)`/`jsonify` and bump `PyYAML==6.0.2`.  
   - **Outcome:** PR checks **pass**; CodeQL alerts **closed**.
3) **Enforce**  
   - Ruleset blocks merges unless both **SAST + SCA** pass → **no risky merges** to `master`.

## Success Criteria
- PRs introducing **≥ High** severity SAST/SCA issues are **blocked** automatically.
- The same PR **passes after remediation**; CodeQL alerts show **Closed**.
- Ruleset **enforces** these checks for all updates to `master`.

## Developer Experience (DX)
- **Zero local setup** — all analysis runs in CI.  
- **Actionable guidance** — alerts include specific, low-friction fixes (e.g., use JSON instead of pickle).  
- **Short feedback loop** — runs on every PR; fixes re-evaluate automatically.

## Risks & Mitigations
- **Noise / False positives** → Start with High/Critical gating; widen later if needed.  
- **Build time** → Keep app minimal; weekly schedule + PR triggers; scale runners if needed.  
- **Emergency changes** → Ruleset **bypass list** (auditable) for controlled exceptions.

## Extensibility
- Add JS/TS by setting `languages: javascript-typescript` in CodeQL.  
- Ingest other scanners via **SARIF upload** to Code Scanning (same gate pattern).  
- Tune severity thresholds, add **secrets scanning**, **IaC** checks, or additional required statuses.

## Evidence
See `/docs/screens/` for:
- Failing PR (SAST + SCA)
- CodeQL alert detail
- Passing PR after fixes
- Closed alerts
- Ruleset requiring checks
