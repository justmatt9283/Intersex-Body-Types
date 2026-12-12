# PW-SDA — Proposed operational workflow

1. Identify an authorized source discussion and record provenance and access scope.
2. Extract minimal claims, preserving uncertainty and separating proposals from decisions.
3. Resolve architecture identifiers against PW-ASA and applicable specifications.
4. Identify affected requirements, versions, interfaces and repository paths.
5. Obtain appropriate approval and privacy review before publishing changes.
6. Prepare a version-controlled change with source references and decision evidence.
7. Commit or merge through the authorized workflow; verify the authoritative branch.
8. Record commit, verification status, unresolved conflicts and supersession links.

```mermaid
flowchart TD
 A[Authorized source] --> B[Provenance and privacy review]
 B --> C[Extract claims and decision status]
 C --> D[Resolve architecture references]
 D --> E{Approval and publication permitted?}
 E -->|No| F[Pending or blocked record]
 E -->|Yes| G[Prepare repository change]
 G --> H[Review and commit]
 H --> I[Verify branch and record revision]
```

A discussion summary is not equivalent to an original source. A successful commit is not proof of architectural adoption or scientific validation.
