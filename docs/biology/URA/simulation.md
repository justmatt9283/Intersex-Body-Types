# URA — Privacy-preserving modeling and simulation interfaces

Project discussions on 2026-11-13 propose both PWGQMS modeling biological interfaces and SESI simulation biological interfaces for URA and G0 female reproductive systems, with individual and offspring identities kept private. SESI-SBI is referenced in repository context; SESI-NBI is also discussed but its exact URA role is unverified.

## Proposed data contract

Use synthetic data by default. For conceptual population modeling, represent aggregate event counts, broad generational and lineage categories, modeled compatibility outcomes, gestational outcomes, resource demand and uncertainty. Collect only fields needed for an explicitly approved purpose. No names, persistent personal identifiers, precise event timestamps or individual reproductive histories in public outputs.

Separate simulation state from public aggregates. Evaluate small-group disclosure, linkage and re-identification risk; suppress or generalize unsafe outputs. Pseudonymization alone does not guarantee anonymity. Any real-data use would require separate lawful, informed consent and privacy review.

## Verification

Check schema scope, provenance, missingness, duplicate events, aggregate consistency and disclosure risk. Record model version, assumptions, random seed and uncertainty. No live biological data collection or executable interface is established by this documentation.
