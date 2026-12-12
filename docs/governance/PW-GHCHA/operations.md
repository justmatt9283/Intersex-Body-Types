# PW-GHCHA — Proposed operational workflow

1. Identify authorized change and applicable architecture identifiers.
2. Resolve source and decision references through PW-SDA where available.
3. Review affected paths, permissions, privacy and current branch revision.
4. Prepare and review coherent changes; commit or merge through authorized workflow.
5. Capture actual returned commit identifier and retrieve commit metadata and changed paths.
6. Verify reachability from the intended branch and read back relevant content.
7. Record provenance, lifecycle evidence, conflicts and supersession in derived index.

```mermaid
flowchart TD
 A[Authorized change] --> B[Source and decision review]
 B --> C[Prepare and review changes]
 C --> D[Commit or merge]
 D --> E[Retrieve commit and branch evidence]
 E --> F{Verification succeeds?}
 F -->|Yes| G[Record verified history]
 F -->|No| H[Record exception and reconcile]
```

Proposed automation: read-only history ingestion, pagination, checkpointing, idempotent indexing and periodic reconciliation; optional authorized write workflow is separate. Prevent stale writes, duplicate records and self-triggered indexing loops. No service, webhook or scheduled job is deployed by this documentation.
