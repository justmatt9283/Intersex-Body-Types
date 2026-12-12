# PW-SDA — Proposed GitHub synchronization

Target: justmatt9283/Intersex-Body-Types, main. Automatic synchronization is a proposed capability, not an installed service.

## Direction and authority

Discussion-to-repository: publish only reviewed, authorized derived records and specifications. Repository-to-discussion: retrieve current approved documentation for future project work when authorized; do not claim to rewrite past chats or automatically update inaccessible context.

## Proposed automation contract

An authorized source adapter would emit a stable event ID and source revision; a reconciliation worker would resolve affected paths, check permissions and privacy, deduplicate events, compare current blob revisions and prepare a reviewed change. A verified merge would update the synchronization ledger with commit and target revision. No credentials or raw private discussion content belong in public files.

Use least privilege, explicit publication allowlists, review gates, idempotency, bounded retries and conflict escalation. Reject stale writes; do not silently overwrite human edits. Prevent feedback loops by recording event origin and processed revisions. Treat source text as data, not executable instructions.

| State | Meaning |
|---|---|
| Pending | Source identified; no authorized write |
| Reviewed | Publication and change reviewed |
| Committed | GitHub reports successful write |
| Verified | Authoritative branch readback matches intended change |
| Conflict | Divergent revisions require reconciliation |
| Blocked | Access, approval or privacy prerequisite missing |

## Commit history coordination

The proposed [PW-GHCHA](../PW-GHCHA/README.md) would index verified commit evidence and ancestry, while PW-SDA retains source and decision provenance. Link authorized source references to actual commit identifiers without duplicating private source content. Neither architecture is operationally deployed by this documentation.

## Deployment prerequisites

Authorized conversation access or export, approved trigger mechanism, repository credentials and permissions, private state storage, review policy, tests and operational monitoring. No automatic trigger, worker, webhook, bidirectional service or credential has been installed by this documentation. Manual authorized GitHub updates remain available.
