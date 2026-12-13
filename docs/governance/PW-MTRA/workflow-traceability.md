# Workflow traceability

The consolidated registry-validation workflow implements immutable transport verification (AVR-GVR), full registry validation and executable fixture tests (FQR), local registration fixtures (partial OQR), evidence collection (AVR-EIR), and weekly continuing checks (AVR-CVR/RVR). Jobs are dependency ordered and fail closed. No write permissions or production test registrations.

Live remote registration, stale-head rejection, rollback injection, integrated prerequisite qualification (IAQR), independent AVR review and final gate (FVGR) require additional evidence; this workflow does not certify them. Existing checkout failure is not presumed repaired by adding a transport gate. No execution success asserted until logs are inspected.
