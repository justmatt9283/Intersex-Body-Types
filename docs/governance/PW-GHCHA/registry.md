# PW-GHCHA — Proposed commit history registry

The Git repository is the primary commit history. A derived index may provide architectural metadata without duplicating Git's object store.

| Field | Meaning |
|---|---|
| repository | Repository identity |
| commit_oid | Exact provider-returned commit object identifier |
| parent_oids | Verified parent identifiers, including merge parents |
| observed_ref | Branch or tag at observation |
| observed_at | Observation timestamp |
| committed_at | Provider-reported commit timestamp |
| change_summary | Reviewed non-sensitive summary |
| changed_paths | Verified affected paths |
| architecture_ids | Applicable standardized identifiers |
| source_refs | Authorized PW-SDA references |
| decision_refs | Approval evidence, if available |
| documentation_revisions | Affected document revisions |
| architecture_versions | Verified formal versions, if available |
| verification_status | Pending, verified, conflict, unavailable or superseded |
| supersession_refs | Revert or replacement references |

Use repository plus commit OID as identity; do not assume a fixed hash length. Branch membership is an observation, not immutable metadata. Preserve author and committer distinctions when needed; avoid copying personal email addresses. Missing fields remain null with reason.

No full commit inventory has been collected. Do not fabricate identifiers or infer parent relationships from chronological order.
