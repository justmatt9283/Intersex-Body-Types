# Terminology registry

Initial registry; expansions below are supported by available project context. Unresolved abbreviations must not be guessed.

| Abbreviation | Formal name |
|---|---|
| IGTBA | Inter-Generational Transition Baseline Architecture |
| LFG | Legacy Founding Generation |
| SSFG | Self-Sustaining Founding Generation |
| URA | Unified Reproductive Architecture |
| HDCS | Hybrid Development and Classification System |
| ICAUA | Individual Cognitive Accessibility and Utilization Architecture |
| PRSS | Pocket Resource Supply System |
| FGWLS | Fractionated Gastrointestinal Waste Liquefaction System |
| UFA | Unified Fold Arrangement |
| UER | Unified Endocrine Regulation |
| PWCH | Project-Wide Coordination Hierarchy |
| PW-SGCL | Project-Wide Scientific Governance Coordination Layer |
| PW-SACA | Project-Wide Scientific Architecture Completeness Auditor |
| PWF-SDF | Project-Wide Fictional Scientific Demonstration Framework |
| PW-ASA | Project-Wide Abbreviation Standardization Architecture |
| PW-TSMF | Project-Wide Terminology Standardization Management Framework |
| IGTBA-HHBTA | Human-to-Humanoid Biological Transition Architecture |
| IGTBA-CDBAR | Compounding Demographic Benefit Assessment Requirement |
| IGTBA-ILILDCPR | Intra-Lineage and Inter-Lineage Demographic Carryover Preservation Requirement |
| SS-CFBC | Species-Specific Canine–Feline Behavioral Compatibility |

Pending full-name verification: TSHBP, IRSS, STLBA, GSDCOA, PMP, SESI, PWGQMS, IASL, PW-SSPMA and referenced subcomponents. Preserve established identifiers pending review; record aliases and deprecated spellings separately.

IRSS has a [dedicated specification record](../biology/IRSS/specification.md); canonical expansion and registration remain pending.

## Subordinate baseline identifiers pending verification

- IGTB-G0 — [SSFG baseline reference](../architecture/IGTBA/baselines/IGTB-G0/README.md); full canonical expansion, version and registration approval unverified.

## Pending registration proposals

- PW-GHCHA — Project-Wide GitHub Commit History Architecture ([specification](../governance/PW-GHCHA/specification.md)); canonical approval unverified. This entry is not an approved registration.

- PW-SDA — Project-Wide Source Discussion Architecture ([specification](../governance/PW-SDA/specification.md)); canonical approval unverified. This entry is not an approved registration.

## PW-ASA canonical registration and GitHub synchronization policy

**Governance:** Project-Wide Abbreviation Standardization Architecture (PW-ASA), under the Project-Wide Coordination Hierarchy (PWCH).

**Requirement identifier (proposed):** PW-ASA-GRSR — GitHub Registry Synchronization Requirement. The identifier is subject to normal collision and governance qualification before becoming canonical.

When the PW-ASA approves a new canonical abbreviation registration or an authorized amendment to an existing one, the corresponding entry in this terminology registry **must be updated as part of the same controlled documentation change**, or tracked as an explicitly pending synchronization item until the GitHub change has been merged into the authoritative branch. A proposal or chat discussion alone must not be described as an approved or deployed canonical registration.

For each approved addition or revision:

1. Verify the full formal name and architectural identity against the authoritative specification and check for abbreviation collisions and conflicting historical uses.
2. Record or update the abbreviation and formal name here, preserving the existing registry entries.
3. Maintain the additional canonical metadata (identity, governing parent, applicability, architecture and registration versions, approval status, source specification, historical aliases, and amendment history) in the corresponding architecture record or a linked structured registry where available. Do not fabricate unavailable fields.
4. Coordinate dependent references through PW-ASA-ADCPI and applicable record-management and governance mechanisms; do not silently alter scientific or biological semantics.
5. Commit the change with a descriptive message, preferably via a reviewed pull request where governance approval is required; preserve historical revisions in Git history.
6. Verify that the updated file is readable on the authoritative branch, that entries are unique and correctly expanded, and that any pending synchronization items are resolved.

**Synchronization states:** *proposed*, *approved / pending GitHub synchronization*, *synchronized / verified*, or *superseded / deprecated*. Registry presence establishes documented terminology, not scientific validation, biological implementation, or operational service certification.

**Operational limitation:** This is a mandatory workflow policy, not a claim of automatic real-time GitHub synchronization. Actual updates require an authorized editor, working GitHub integration, and successful write and verification. Immutable or inaccessible past conversations remain historical sources, not automatically rewritten records.
