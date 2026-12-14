# Registry verification negative-test correction

Baseline run 49205557682: 76 modules validated, 36 tests passed. Source inspection found unchecked main-index bullet links, orphan secondary indexes, empty/duplicate legacy inventories and symlink traversal. Added rejection checks and five negative regression fixtures. These are source-inspection findings, not observed failures in the authoritative registry. Existing records unchanged. Fresh CI required. Legacy archive content authentication and lifecycle evidence verification remain separate requirements.
