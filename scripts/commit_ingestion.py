"""Read-only, deterministic commit ancestry ingestion using GitHub API."""
import argparse
import datetime
import json
import re
import subprocess
from pathlib import Path

OID = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})")

def api(path):
    return json.loads(subprocess.check_output(["gh", "api", path], text=True))

def ingest(repo, head, read=api):
    if not OID.fullmatch(head):
        raise ValueError("invalid head identifier")
    pending = [head]
    records = {}
    while pending:
        oid = pending.pop()
        if oid in records:
            continue
        if not OID.fullmatch(oid):
            raise ValueError("invalid parent identifier")
        c = read(f"repos/{repo}/git/commits/{oid}")
        if c["sha"] != oid or not OID.fullmatch(c["tree"]["sha"]):
            raise ValueError("commit identity mismatch")
        parents = [p["sha"] for p in c["parents"]]
        records[oid] = {
            "repository": repo, "commit_oid": oid, "parent_oids": parents,
            "tree_oid": c["tree"]["sha"],
            "committed_at": c.get("committer", {}).get("date"),
            "change_summary": None, "changed_paths": None,
            "architecture_ids": None, "source_refs": None, "decision_refs": None,
            "documentation_revisions": None, "architecture_versions": None,
            "supersession_refs": None,
            "verification_status": "pending",
            "identity_verification": "api_verified",
            "missing_fields_reason": "Content, path and governance review not performed"
        }
        pending.extend(parents)
    return [records[k] for k in sorted(records)]

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--repo", required=True)
    p.add_argument("--head", required=True)
    p.add_argument("--ref", required=True)
    p.add_argument("--output", required=True)
    a = p.parse_args()
    if a.ref != "refs/heads/main":
        raise ValueError("only authoritative main is supported")
    path = f"repos/{a.repo}/git/ref/heads/main"
    if api(path)["object"]["sha"] != a.head:
        raise ValueError("stale main observation")
    records = ingest(a.repo, a.head)
    if api(path)["object"]["sha"] != a.head:
        raise ValueError("main moved during ingestion")
    result = {"schema_version": 1, "repository": a.repo, "observed_ref": a.ref,
              "head": a.head, "observed_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
              "commit_count": len(records), "records": records}
    output = Path(a.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    temp = output.with_suffix(".tmp")
    temp.write_text(json.dumps(result, indent=2) + "\n")
    temp.replace(output)
    print(f"Ingested {len(records)} unique commits")

if __name__ == "__main__":
    main()
