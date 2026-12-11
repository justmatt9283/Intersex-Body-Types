# URA — Conceptual reproductive pathways

The diagram is a proposed simulation decision flow, not an anatomical or clinical procedure.

```mermaid
flowchart TD
 A[Voluntary reproductive intent] --> B{Applicable species and lineage rules known?}
 B -->|No| X[Unresolved: no eligibility assertion]
 B -->|Yes| C{Modeled compatibility and safety conditions met?}
 C -->|No| Y[No eligible modeled pathway]
 C -->|Yes| D[Resolve IGTBA and applicable HDCS rules]
 D --> E[Select authorized generational pathway]
 E --> F[Evaluate gestational and resource constraints]
 F --> G[Model outcomes and uncertainty]
 G --> H[Apply qualified offspring inheritance rules]
 G --> I[Privacy-preserving aggregate simulation output]
```

## Pathway distinctions

Intra-generational continuity and inter-generational transition are distinct classifications. Intra-lineage and inter-lineage reproduction describe lineage relationships, not necessarily generational transitions. Neither classification establishes biological compatibility by itself.

LFG-to-SSFG continuity, LFG-to-G1 transition, SSFG intra-generational continuity and subsequent IGTBA-governed reproduction require individually verified eligibility rules. The original URA mechanism and exact pathway coverage remain unverified.

No reproductive obligation follows from modeled eligibility. Model unsuccessful outcomes and uncertainty rather than assuming every eligible pathway produces viable offspring.
