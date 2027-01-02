# hot_folder — Implementation Roadmap

**Canonical engineering roadmap** · Review baseline: 2026-12-14 · Status: **NOT ASSESSED**

- Repository: `binesheb/hot_folder`
- Product scope, lifecycle, users, supported platforms, data classes and constraints: derive from PRD, README, source and deployment evidence. Unknowns remain NOT ASSESSED.

## Standards baseline (apply proportionately)

- [NIST SSDF SP 800-218 v1.1](https://csrc.nist.gov/pubs/sp/800/218/final) for secure SDLC.
- [OWASP ASVS 5.0.0](https://asvs.owasp.org/), [OWASP Top 10](https://owasp.org/www-project-top-ten/) and [Cheat Sheets](https://cheatsheetseries.owasp.org/) for web/API only; select verification level after threat modelling.
- [CWE](https://cwe.mitre.org/) for weakness classification.
- [SLSA v1.2](https://slsa.dev/spec/v1.2/) and [OpenSSF Scorecard](https://scorecard.dev/) for supply-chain security.
- Applicable [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks) and vendor hardening guidance for actual platforms.
- Adapt for desktop/mobile/embedded/network/data/library/docs projects; this roadmap is not a certification claim.

## Requirements and architecture

- [ ] Identify authoritative PRD; record PRD NOT PRESENT if absent and decide whether one is needed.
- [ ] Trace requirements to source components, tests and acceptance evidence; reconcile stale/contradictory documents.
- [ ] Document scope, users, data classification, interfaces, dependencies, trust boundaries and threat model.
- [ ] Maintain architecture diagrams and ADRs for material decisions.
- [ ] Link existing plans/security/operations documents; keep this as the canonical implementation roadmap.

## Phases

| Phase | Exit criteria | Status |
|---|---|---|
| P0 Discovery | Inventory PRD, source, tests, dependencies, CI, deployment, documentation | NOT ASSESSED |
| P1 Design | Architecture, threat model, data flows, ADRs and acceptance criteria | NOT ASSESSED |
| P2 Foundation | Reproducible build, config/secrets model, CI and test harness | NOT ASSESSED |
| P3 Delivery | Traceable feature implementation and acceptance tests | NOT ASSESSED |
| P4 Assurance | Security, dependency, static, integration, resilience and recovery tests | NOT ASSESSED |
| P5 Release | Versioning, release notes, SBOM, provenance/signing where feasible, deployment and rollback | NOT ASSESSED |
| P6 Operations | Monitoring, alerting, backup/restore, support and vulnerability response | NOT ASSESSED |

## Security and privacy workstream

- [ ] Threat model assets, entry points, trust boundaries and abuse cases.
- [ ] Verify authentication, authorization, least privilege and tenant/site isolation where applicable.
- [ ] Validate input/output, file handling, injection defenses, rate limits and abuse protections.
- [ ] Scan secrets; protect credentials in source, logs, images, CI and artifacts; define rotation and incident response.
- [ ] Review cryptography, key/certificate lifecycle, data minimization, retention, deletion and auditability.
- [ ] Review dependencies, provenance, licenses, patching, CI permissions, branch protection and workflow pinning.
- [ ] Review container/host/network exposure, service accounts, filesystem permissions and backups where applicable.
- [ ] For device/firmware, assess enrollment, debug interfaces, secure boot, signed OTA and anti-rollback.
- [ ] Record findings with stable ID, severity, confidence, path/line, evidence, impact, standard mapping, remediation, verification and residual risk.

## Quality, release and operations gates

- [ ] Automated unit/integration/end-to-end and negative/authorization tests as relevant.
- [ ] Static analysis, lint/format/type checks, dependency/SCA, license and secret scans.
- [ ] IaC/container/device/configuration scans as applicable.
- [ ] SBOM and artifact integrity/provenance; signing where supported.
- [ ] Performance, compatibility, accessibility and resilience checks as relevant.
- [ ] Migration, backup restore, rollback and disaster-recovery rehearsal for stateful systems.
- [ ] Document installation, configuration, ports/network flows, secrets, data persistence, migrations, health checks, monitoring, backup/restore, upgrades, rollback and support.

## Work register and status rules

Allowed statuses: **NOT ASSESSED, OPEN, PLANNED, IN PROGRESS, BLOCKED, FIXED—UNVERIFIED, VERIFIED, ACCEPTED RISK**. VERIFIED requires implementation evidence, test result, reviewer and date. Accepted risk requires rationale, approver and review date. Never infer compliance from a checklist.

| ID | Task | Priority | Status | Acceptance evidence |
|---|---|---|---|---|
| ENG-001 | Complete repo, PRD and requirements baseline | High | NOT ASSESSED | Inventory and traceability |
| SEC-001 | Threat model and applicable security assessment | High | NOT ASSESSED | Threat model and mapped tests |
| QA-001 | Automated quality/security gates | High | NOT ASSESSED | Passing CI reports |
| OPS-001 | Deployment, rollback and recovery validation | High | NOT ASSESSED | Rehearsal or justified N/A |

Every finding must record severity, confidence, exact path/line, evidence, impact, applicable control, remediation, verification criteria, dependency, owner only if known and residual risk.

## Change control

Documentation changes may proceed safely. Production, credentials, personal data, network exposure, firmware, destructive migrations and persistent storage changes require explicit approval, backup, change plan and rollback. Do not claim fixes without implementation and verification. Reassess each audit cycle and preserve history.

## Review log

| Date | Result |
|---|---|
| 2026-12-14 | Standard roadmap baseline created; project-specific state remains NOT ASSESSED pending evidence-based review |


## Governance addendum — phased milestones and observability

This supplements the canonical roadmap and does not assert that controls are already implemented.

### Phased milestones

| Phase | Deliverable | Owner | Status | Dependencies | Acceptance evidence |
|---|---|---|---|---|---|
| 1. Baseline | Confirm scope, lifecycle, requirements/PRD traceability, architecture and ADRs | NOT ASSIGNED | NOT ASSESSED | Project context | Approved traceability and ADR record |
| 2. Engineering | Implement prioritized work with unit, integration and regression tests | NOT ASSIGNED | NOT ASSESSED | Phase 1 | Reproducible build and passing tests |
| 3. Assurance | Complete risk-appropriate SAST, SCA, secret, license and supply-chain checks | NOT ASSIGNED | NOT ASSESSED | Phase 2 | Scan evidence and dispositioned findings |
| 4. Release | Verify deployment, rollback, operational documentation and recovery | NOT ASSIGNED | NOT ASSESSED | Phase 3 | Release and rollback evidence |

### Operations, observability and incident response

Define project-appropriate health signals, structured logs, metrics, diagnostics, alert thresholds, audit events, retention limits and escalation/runbook links. Desktop/Windows utilities should expose safe operation outcomes, error diagnostics and update integrity without logging personal files or secrets. Define support collection boundaries and retention. Existing instrumentation and operational tests remain NOT ASSESSED until verified in source and runtime evidence.

### Release-gate evidence

Record build/test commands and results, SAST/SCA/secret/license outputs, applicable packaging/update integrity checks, SBOM and provenance where feasible, least-privilege CI review, deployment/rollback evidence and recovery evidence where stateful data exists. Apply NIST SSDF SP 800-218 v1.1, CWE classifications, SLSA and OpenSSF Scorecard practices; apply OWASP ASVS 5.0.0 only where web/API components exist, and relevant CIS/vendor guidance for the target platform. Do not claim compliance from this checklist. Status remains NOT ASSESSED until evidence, reviewer and review date are recorded.

## HF-MAINT-001 — Desktop startup entry point

- **Severity / confidence:** High functional impact / high confidence.
- **Evidence:** Prior main commit `6f18def79b056d234b242cb7016edd6b9e8541a9`, file `source_code`: defines `PrintFolderApp` but never constructs a QApplication or starts its event loop when run directly.
- **Impact:** The documented Windows prototype can import or compile, yet invoking its script does not open the desktop application.
- **Remediation:** Add an explicit guarded entry point; retain the window for the event loop; document `python source_code` and add a Windows startup regression to the existing Windows CI. Startup must not start monitoring or send any print job.
- **Status:** VERIFIED for automated Windows desktop startup (2026-12-24; reviewer: repository maintenance). Initial run #48 on `ac2f09c49392def9b530836f5b6f2602f7a6a674` passed dependency consistency, compile, and import checks but failed the startup test without a Python diagnostic. The revised harness avoids altering the SIP-provided event-loop method, uses the native Windows platform plugin, and enables Python diagnostics. Exact failure cause remains unconfirmed. Retry #49 on `03c39849540255bbfc4fb62c22c34b93dec90d58` produced a native Windows access violation constructing QApplication at `source_code:178`, with PyQt5 5.15.12 / Qt5 5.15.2 / SIP 12.20.2. The 5.15.12 wheel was newly published on 2026-12-22 ([PyPI](https://pypi.org/project/PyQt5/5.15.12/)); temporarily exclude only that version in the dependency manifest to test compatibility with the prior release and retain the full native startup smoke. The bounded compatibility test succeeded: exact code/dependency SHA `4af55befae4bda7a22f472a3b3ce6b4d758e0542`, [CI #50](https://github.com/binesheb/hot_folder/actions/runs/51495228854), all checks passed. Windows Python 3.11.9 with PyQt5 5.15.11, Qt5 5.15.2, SIP 12.20.2 and pywin32 312 reported no broken requirements; the real idle-window startup test passed (1 test, 2.495 s), asserting no print invocation. The result supports temporary exclusion of 5.15.12 on this tested combination but does not establish an upstream root cause. Recheck a newer maintained binding and security advisories before removing the exclusion; Windows/Qt dependency security status otherwise remains NOT ASSESSED.
- **Acceptance criteria:** Existing imports and compilation pass; startup regression executes the script as `__main__` and observes one visible window, inactive monitoring, disabled Start, enabled folder selection, no selected folder and no ShellExecute calls.
- **Dependencies / verification boundary:** Windows + PyQt5 + pywin32. CI smoke tests run a real Qt event loop in an instrumented application subclass and mock printing; actual interactive startup, printer behavior and unattended file stability remain separate physical Windows qualification.
- **Residual risk:** A passing startup test does not establish safe or correct unattended printing. No release or production use is authorized. Keep the experimental status until file-copy, error, retry and printer-specific acceptance tests pass.

## HF-PRINT-002 — consecutive file stability before print submission (2026-12-31)

- Base `d27fee4d6bf04c59ba3a73643dab4ce03865350f`. Existing README safe partial-copy handling and prototype stability requirement; owner standing authorization for routine existing-product corrections (31 Dec 15:08 and 18:09 IST). Draft Windows EXE redesign PR #7 untouched.
- A failed folder scan previously kept the last good stability snapshot. A later poll could submit without two consecutive successful observations. Per-file metadata was also gathered from separate calls and lacked file identity. Recheck one regular-file stat snapshot per successful poll, reset the pending observation after a scan/stat error, compare device/inode/size/mtime, and avoid retrying an ambiguous ShellExecute result. Never start monitoring or send an actual print job in CI.
- Acceptance: mocked printing + synthetic files verify scan interruption, stat interruption, changed file identity, ignoring directories and no repeat submission after failure; keep native idle startup check. This is not proof of completed print or fully copied files; real printer/copy/restart acceptance and packaged EXE remain open. Status: IMPLEMENTED—VERIFICATION PENDING.

Verification (2026-12-31): exact source `f5c29359d465825d949bddf0e2eb0339cef0e15b`, [Windows CI 53005350407](https://github.com/binesheb/hot_folder/actions/runs/53005350407) passed all five tests, dependency consistency, compilation and imports. Four synthetic polling regressions passed (directory scan failure, file metadata failure, identity replacement with same size/time, ignored directory and failure not retried), plus native Qt idle startup. ShellExecute mocked in every test, no physical print request, production configuration or packaged release. VERIFIED SOURCE/CI for HF-PRINT-002; real file-copy, printer, restart-safe ledger and packaged EXE acceptance remain open. Draft PR #7 unchanged.

## HF-PRINT-002A — Reject linked print inputs (2 Jan 2027)

Existing HF-PRINT-002 regular-file safety requirement and owner standing approval for routine PRD maintenance. Base `3ef1d6efd01bfa7ea61b394bf890c731a5bbe93e`. A metadata poll previously followed a file link, allowing an observed regular target outside the selected folder to be submitted. The prototype now requests non-following metadata and discards symbolic links and observed Windows reparse-point inputs before associating them with print submission. Tests exercise link/reparse metadata and replacement of an already pending file with a link; ShellExecute is mocked. Existing stable ordinary-file and idle-startup behavior remain unchanged. This does not eliminate all path races or establish printer completion, safe unattended use, EXE delivery or acceptance on the actual printer. Draft PR #7 remains separate. Status: IMPLEMENTED—VERIFICATION PENDING.

Verification (2 Jan 2027): exact source `836fb28bb7092d4c7084a51a60463fca8e79dcac`, [Windows CI 53263840836](https://github.com/binesheb/hot_folder/actions/runs/53263840836), all seven tests passed (six polling tests and native idle startup), dependency consistency, compile and import checks passed. All print calls mocked. VERIFIED SOURCE/CI only; physical Windows file-copy/printer, restart and packaged EXE acceptance remain open. No actual print submission or release.
