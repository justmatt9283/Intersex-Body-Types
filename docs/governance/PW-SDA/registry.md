# PW-SDA — Source discussion registry

Proposed schema; not an operational database. Use stable opaque record identifiers, not invented conversation URLs.

| Field | Meaning |
|---|---|
| source_id | Stable local source reference |
| source_title | Authorized discussion title |
| source_date | Recorded date and precision |
| source_locator | Authorized locator, if available; otherwise null |
| source_kind | Original discussion, summary, specification or decision |
| access_scope | Private, restricted or approved public metadata |
| architecture_ids | Affected architectural identifiers |
| claim_summary | Minimal reviewed non-sensitive summary |
| decision_status | Proposed, approved, rejected, superseded or unknown |
| decision_ref | Evidence of approval, if available |
| target_paths | Relevant repository paths |
| target_revision | Verified commit or null |
| sync_status | Pending, reviewed, committed, verified, conflict or blocked |
| supersedes | Prior record reference, if applicable |

## Initial source inventory

| Local reference | Source | Date | Evidence | Topics |
|---|---|---|---|---|
| SDA-S001 | Assess PW-SDA Addition | 2026-12-11 | Conversation summary | Architecture proposal, permanent adoption, retroactive incorporation, automatic GitHub synchronization, PW-ASA registration |

SDA-S001 is a documentation-local proposed identifier, not a platform conversation ID. Original transcript and approval evidence are unavailable. No private transcript is reproduced. Public metadata requires review before publication; keep sensitive source locators in authorized private records.
