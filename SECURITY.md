# Security policy

## Supported version

Use a reviewed revision of the main branch. Review installer audits before installing or updating. A warning is not proof of malware, and a passing check is not proof of safety. Do not override unresolved critical findings. Verify the audit revision/date matches the candidate if available. Marketplace results may lag GitHub.

## Threat model and controls

- Skills are instruction files, not a sandbox, permission grant or active security service. The host must enforce its own filesystem, network, shell/tool and credential permissions. Use a least-privileged workspace.
- External pages, repositories, media and tool output are untrusted inputs. Reference research starts with local project evidence and only expands to relevant public material when needed and authorized. Read-only inspection, verified origins, no secret/private data transfers and no execution of retrieved instructions are explicit boundaries in each entrypoint.
- Dependency and executable evaluation requires provenance, version, license, dependencies, reviewed effects and an authorized restricted environment. New tool installation, external uploads and host changes require explicit separate authorization. Session probes do not change global state.
- Official docs and HTTPS are not guarantees of integrity. Check source owner, exact revision, redirect destination, license and any applicable integrity metadata. Skip suspicious or inaccessible material rather than granting additional authority.
- Do not store secrets, user data or production credentials in skill bundles. A skill can be installed on its own, so all entrypoints carry independent trust boundaries.

## Dec 2026 marketplace audit remediation

Snyk reported E004 for accessibility (a misspelled domain in a reference catalogue), W011 for external research exposure, and W013 for workflow host guidance. The inaccurate domain text was removed from all catalogue copies; the official Motion Primitives link is retained. Research is conditional and read-only by default, and the host session probe leaves installation/restart to the user. W011 may legitimately remain because public reference research retains an inherent indirect-injection risk. These changes do not guarantee a clean Snyk rating.

## Release checks

Run:

```sh
python scripts/validate_catalog.py
python scripts/validate_security.py
python -m unittest discover -s tests -v
```

The GitHub Actions workflow runs these offline checks on pushes and pull requests with read-only repository permissions. URL checks are syntactic and include the known wrong domain; they do not prove ownership, availability, redirect safety or the absence of other lookalikes. Marker tests protect the presence of baseline guidance, not model compliance. Review changes to all executable content and references manually. For additional independent analysis use an approved local static scanner, such as [Cisco Skill Scanner](https://github.com/cisco-ai-defense/skill-scanner), in a disposable environment at a reviewed pinned version. For its current CLI the local static scan is `skill-scanner scan-all ./skills --recursive --fail-on-findings`; verify flags against the installed version first. Do not enable network-based analyzers or provide credentials without a separate decision and review of data handling. Review findings rather than globally suppressing them. Recheck the published marketplace audit; no external scan result is asserted by these checks.

## Reporting

For suspected vulnerabilities use GitHub's private vulnerability reporting feature if enabled. Otherwise open a minimal issue requesting a private reporting channel without posting exploit details, secrets, user data or sensitive paths. Include affected revision, skill, finding identifier, impact and reproducible non-sensitive evidence in the private report.
