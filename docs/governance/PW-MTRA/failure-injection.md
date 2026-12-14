# Live transport failure injection

Run 27 passed all four jobs. Added isolated read-only matrix jobs using actual GitHub API and remote fetch with controlled direct-fetch failure or all-fetch failure. Recovery must verify exact HEAD; exhaustion must fail closed before checkout. Expected failure is asserted, not ignored. Evidence gate requires both matrix cases. No production refs altered by injection. Live results pending; injected script mirrors production transport with a fetch wrapper, not a real service outage.
