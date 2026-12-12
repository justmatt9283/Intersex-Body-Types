# IRSS — Proposed resource accounting model

For each resource class and time interval, use a consistent unit and system boundary:

change in inventory = inflow + modeled production - delivered amount - other outflow - losses - internal consumption.

Production is zero unless explicitly supported by the model; transfers between IRSS and another subsystem must reconcile at both boundaries. Energy and material accounting are separate, with conversions specified. No negative inventory or unaccounted creation is permitted.

Track demand, delivered amount, unmet demand, source depletion, transfer efficiency and uncertainty. Where IRSS and PRSS share a source, reconcile combined allocation and prevent double counting. No numerical capacity, resource composition, efficiency or offspring support count is established.
