# Immutable commit verification (PW-MTRA-AVR-GVR / EIR)

Standalone read-only workflow checks event commit identity via GitHub API before checkout, checks out the exact event SHA, compares local HEAD and tree to API evidence, and requires a clean working tree. Runs on main pushes and manual dispatch. Failure is not a qualification pass. Existing qualification workflow retains its own transport gate. No fallback to moving branch, no force updates. Deployment does not establish resolution of prior remote-ref failures; inspect actual run results.
