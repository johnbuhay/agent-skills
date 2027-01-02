# Release engineering
The discipline of turning reviewed source into running software repeatably, so that no release is a one-off.

## Key ideas
- **Self-service:** product teams run their own releases with shared tooling and good defaults; people step in only on problems.
- **Frequent, small releases:** fewer changes per release make testing, diagnosis and rollback easier. Some teams deploy every build that passes; others choose from a pool of green builds.
- **Hermetic builds:** results depend only on versioned inputs (source, toolchain, libraries), never on the build host or live external services.
- **Enforced policy:** access control and review gate source changes, release definitions, release creation, cherry-picks, deployment and build configuration.
- **Automated everything:** builds, tests and deployments are done by machines (workbook, 2018).

## How to apply
1. Cut a release branch from mainline at a revision that passed continuous tests. Fix on mainline and cherry-pick; do not merge back. The release contents are then exactly known.
2. Rebuild old releases with the toolchain of that revision.
3. Re-run tests on the release branch, since cherry-picks can create code that never existed on mainline. Keep the audit trail.
4. Package artifacts with a unique, verifiable version and signature; move labels (canary, production) to mark promotion. Binaries should report their own revision and build ID.
5. Generate a list of changes per release; it shortens incident diagnosis.
6. Match rollout speed to risk: automatic for pre-production, exponential cluster by cluster for large user-facing services, days with geographic interleaving for sensitive infrastructure.
7. Version configuration with the same rigour and let it ship separately when useful. See [configuration](configuration.md).
8. Separate things that change at different rates, using feature flags, so one bad feature can be turned off without rolling back the binary.

## Measure
- Time from change to production.
- Share of releases that ship without serious defects or SLO violations.
- Where in the pipeline defects are caught, and which steps could be earlier or parallel.

## Watch out for
- Adding release engineering late; retrofitting costs more than starting with it.
- Developers handing builds over a wall instead of agreeing how they are built and deployed.
- Checked-in state drifting from running state.
- Infrastructure owners pushing incompatible changes onto users without automated migration (churn).
- No rollback path: patching forward during an outage prolongs it.

The book describes Google's own tools (2016); the workbook restates the principles in tool-neutral form. Use the principles.

## Since publication (not from the sources)
Common present-day equivalents are CI pipelines producing immutable, digest-pinned images with provenance attestations (SLSA, Sigstore), and GitOps controllers for deployment. Trunk-based development with flags often replaces long-lived release branches.

## Related
[canarying](canarying.md), [testing for reliability](testing-for-reliability.md), [configuration](configuration.md), [launches](launches.md), [automation](automation.md), [error budgets](error-budgets.md)

## Sources
- https://sre.google/sre-book/release-engineering/
- https://sre.google/workbook/canarying-releases/
- https://sre.google/sre-book/reliable-product-launches/

_Created using Anthropic Claude._
