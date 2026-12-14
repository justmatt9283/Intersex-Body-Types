#!/usr/bin/env python3
"""Validate registry or stage an authorized registration in a clean checkout."""
import argparse, pathlib, re, sys, subprocess, json
ROOT=pathlib.Path("docs/standards/terminology")
INDEX=ROOT.parent/"terminology.md"
ID=re.compile(r"[A-Z][A-Z0-9-]+")
def links(path):
    return re.findall(r"^\s*- \[([^\]]+)\]\(([^)]+)\)",path.read_text(),re.M)
def validate():
    errors=[]; seen=set(); referenced=set()
    domains={p.parent.name for p in ROOT.glob("*/index.md")}
    if not domains: errors.append("empty registry")
    for p in [INDEX,ROOT,*ROOT.rglob("*")]:
        if p.is_symlink(): errors.append("symlink not permitted "+str(p))
    if errors: raise ValueError("; ".join(errors))
    for p in ROOT.glob("*/references.md"):
        if p.parent.name not in domains: errors.append("orphan secondary index "+str(p))
    for label,target in links(INDEX):
        if not re.fullmatch(r"terminology/[a-z][a-z0-9-]*/index.md",target): errors.append("invalid main index entry "+label)
    domain_links=[(label,target) for label,target in links(INDEX) if re.fullmatch(r"terminology/[^/]+/index.md",target)]
    indexed={target.split("/")[1] for _,target in domain_links}
    if len(domain_links)!=len(indexed) or any(label!=target.split("/")[1] for label,target in domain_links): errors.append("duplicate or mislabeled domain index")
    if domains!=indexed: errors.append("domain index mismatch")
    for d in sorted(domains):
        if not re.fullmatch(r"[a-z][a-z0-9-]*",d): errors.append("invalid domain "+d)
        for label,target in links(ROOT/d/"index.md"):
            if not ID.fullmatch(label) or target!=f"terms/{label}.md": errors.append("invalid index entry "+label); continue
            p=ROOT/d/target
            if label in seen: errors.append("duplicate "+label)
            seen.add(label); referenced.add(p)
            if not p.is_file(): errors.append("missing "+str(p)); continue
            s=p.read_text()
            for field in [f"Canonical identifier: {label}",f"Primary domain: {d}","Formal name:","Registration status:","Source:","Scientific validation:","Entry revision:","Architecture version:","Governing parent:"]:
                key=field.split(":")[0]+":"
                values=[line[len("- "+key):].strip() for line in s.splitlines() if line.startswith("- "+key)]
                if len(values)!=1 or not values[0] or (not field.endswith(":") and values[0]!=field.split(":",1)[1].strip()): errors.append("metadata "+label+" "+field)
    if referenced!=set(ROOT.glob("*/terms/*.md")): errors.append("orphan or missing modules")
    for p in referenced:
        if not p.is_file(): continue
        content=p.read_text()
        related=set()
        for line in content.splitlines():
            if line.startswith("- Entry revision:") and not re.fullmatch(r"- Entry revision: [1-9][0-9]*",line): errors.append("invalid revision "+str(p))
            if line.startswith("- Related term:"):
                m=re.fullmatch(r"- Related term: ([A-Z][A-Z0-9-]+)",line)
                if not m or m[1] not in seen or m[1]==p.stem or m[1] in related: errors.append("invalid related term "+str(p))
                else: related.add(m[1])
    for d in sorted(domains):
        secondary=ROOT/d/"references.md"
        if not secondary.exists(): continue
        labels=set()
        for label,target in links(secondary):
            matches=[p for p in referenced if p.stem==label and p.parent.parent.name!=d]
            if len(matches)!=1 or label in labels or target!=f"../{matches[0].parent.parent.name}/terms/{label}.md": errors.append("invalid secondary reference "+label)
            labels.add(label)
    archive=ROOT/"legacy-2026-12-12.md"
    legacy_rows=re.findall(r"^\| ([A-Z][A-Z0-9-]+) \| (.+?) \|$",archive.read_text(),re.M)
    if not legacy_rows: errors.append("empty legacy inventory")
    if len({ident for ident,_ in legacy_rows})!=len(legacy_rows): errors.append("duplicate legacy identifier")
    for ident,name in legacy_rows:
        if ident not in seen: errors.append("legacy identifier missing "+ident)
        else:
            matches=list(ROOT.glob(f"*/terms/{ident}.md"))
            if len(matches)!=1 or not any(f"- {key}: {name}" in matches[0].read_text().splitlines() for key in ("Formal name","Historical name")): errors.append("legacy name mismatch "+ident)
    if errors: raise ValueError("; ".join(errors))
    return len(seen)
TRANSITIONS={
    "proposed":{"under reconciliation"},
    "under reconciliation":{"approved / pending GitHub synchronization"},
    "approved / pending GitHub synchronization":{"synchronized / verified"},
    "synchronized / verified":{"deprecated","superseded"},
}
def transition(a):
    if not ID.fullmatch(a.id) or not a.source.strip() or any(c in a.source for c in "\r\n"): raise ValueError("invalid transition evidence")
    if subprocess.check_output(["git","status","--porcelain"],text=True).strip(): raise ValueError("clean checkout required")
    validate()
    matches=list(ROOT.glob(f"*/terms/{a.id}.md"))
    if len(matches)!=1: raise ValueError("unknown identifier")
    p=matches[0]; old=p.read_text()
    status=re.search(r"^- Registration status: (.+)$",old,re.M)[1]
    if a.status not in TRANSITIONS.get(status,set()): raise ValueError("unauthorized transition")
    if a.status=="synchronized / verified": raise ValueError("requires authoritative remote readback; not supported by local staging")
    rev=int(re.search(r"^- Entry revision: ([1-9][0-9]*)$",old,re.M)[1])
    updated=re.sub(r"^- Registration status: .+$",lambda _: "- Registration status: "+a.status,old,flags=re.M)
    updated=re.sub(r"^- Entry revision: .+$",f"- Entry revision: {rev+1}",updated,flags=re.M)
    updated+=f"\n- Lifecycle history: {status} -> {a.status}; evidence: {a.source}\n"
    try:
        p.write_text(updated)
        validate()
    except Exception:
        p.write_text(old)
        raise

def cross_reference(a):
    if not ID.fullmatch(a.id) or not re.fullmatch(r"[a-z][a-z0-9-]*",a.domain): raise ValueError("invalid reference")
    if subprocess.check_output(["git","status","--porcelain"],text=True).strip(): raise ValueError("clean checkout required")
    validate()
    matches=list(ROOT.glob(f"*/terms/{a.id}.md"))
    if len(matches)!=1 or not (ROOT/a.domain/"index.md").is_file(): raise ValueError("unknown term or domain")
    primary=matches[0].parent.parent.name
    if primary==a.domain: raise ValueError("primary domain cannot be secondary")
    p=ROOT/a.domain/"references.md"; old=p.read_text() if p.exists() else None
    if old and any(label==a.id for label,_ in links(p)): raise ValueError("duplicate secondary reference")
    try:
        p.write_text((old or "# Secondary canonical references\n\n")+f"- [{a.id}](../{primary}/terms/{a.id}.md)\n")
        validate()
    except Exception:
        if old is None: p.unlink(missing_ok=True)
        else: p.write_text(old)
        raise

def register(a):
    if not ID.fullmatch(a.id) or not re.fullmatch(r"[a-z][a-z0-9-]*",a.domain): raise ValueError("invalid identifier/domain")
    if any("\n" in v or "\r" in v or not v.strip() for v in [a.name,a.source]): raise ValueError("invalid metadata")
    if subprocess.check_output(["git","status","--porcelain"],text=True).strip(): raise ValueError("clean checkout required")
    validate()
    if list(ROOT.glob(f"*/terms/{a.id}.md")): raise ValueError("identifier already exists; use reviewed amendment")
    d=ROOT/a.domain; idx=d/"index.md"; p=d/"terms"/(a.id+".md")
    original=INDEX.read_text(); old=idx.read_text() if idx.exists() else None
    try:
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(f"# {a.id}\n\n- Canonical identifier: {a.id}\n- Formal name: {a.name}\n- Primary domain: {a.domain}\n- Registration status: approved / pending GitHub synchronization\n- Entry revision: 1\n- Architecture version: Not independently established\n- Source: {a.source}\n- Governing parent: Not independently established\n- Scientific validation: not asserted\n")
        idx.write_text((old or f"# {a.domain} — Canonical Registry Domain Index\n\n")+f"- [{a.id}](terms/{a.id}.md)\n")
        if old is None: INDEX.write_text(original+f"\n- [{a.domain}](terminology/{a.domain}/index.md)\n")
        validate()
    except Exception:
        p.unlink(missing_ok=True)
        if old is None: idx.unlink(missing_ok=True)
        else: idx.write_text(old)
        INDEX.write_text(original); raise
def amend(a):
    """Stage a reviewed source correction or related-term addition; preserve identity and status."""
    if not ID.fullmatch(a.id) or not a.source.strip() or any(c in a.source for c in "\r\n"): raise ValueError("invalid amendment")
    if subprocess.check_output(["git","status","--porcelain"],text=True).strip(): raise ValueError("clean checkout required")
    validate()
    matches=list(ROOT.glob(f"*/terms/{a.id}.md"))
    if len(matches)!=1: raise ValueError("unknown identifier")
    p=matches[0]; original=p.read_text()
    revisions=re.findall(r"^- Entry revision: ([1-9][0-9]*)$",original,re.M)
    if len(revisions)!=1: raise ValueError("unique entry revision required")
    updated=re.sub(r"^- Entry revision: [1-9][0-9]*$",f"- Entry revision: {int(revisions[0])+1}",original,flags=re.M)
    updated+=f"\n- Amendment source: {a.source}\n"
    if a.name:
        if not a.name.strip() or any(c in a.name for c in "\r\n"): raise ValueError("invalid formal name")
        old=re.search(r"^- Formal name: (.+)$",original,re.M)[1]
        if old==a.name: raise ValueError("unchanged formal name")
        if old=="Unresolved": raise ValueError("identity resolution requires separate governance review")
        updated=re.sub(r"^- Formal name: .+$",lambda _: "- Formal name: "+a.name,updated,flags=re.M)
        if f"- Historical name: {old}" not in original.splitlines(): updated+=f"- Historical name: {old}\n"
    if a.related:
        if not ID.fullmatch(a.related) or a.related==a.id: raise ValueError("invalid related identifier")
        if f"- Related term: {a.related}" in original.splitlines(): raise ValueError("duplicate related identifier")
        updated+=f"- Related term: {a.related}\n"
    try:
        p.write_text(updated)
        validate()
    except Exception:
        p.write_text(original)
        raise

if __name__=="__main__":
    parser=argparse.ArgumentParser(); sub=parser.add_subparsers(dest="cmd",required=True); sub.add_parser("validate")
    reg=sub.add_parser("register")
    for k in ["id","name","domain","source"]: reg.add_argument("--"+k,required=True)
    amendment=sub.add_parser("amend")
    amendment.add_argument("--id",required=True); amendment.add_argument("--source",required=True); amendment.add_argument("--related"); amendment.add_argument("--name")
    cross=sub.add_parser("cross-reference"); cross.add_argument("--id",required=True); cross.add_argument("--domain",required=True)
    lifecycle=sub.add_parser("transition"); lifecycle.add_argument("--id",required=True); lifecycle.add_argument("--status",required=True); lifecycle.add_argument("--source",required=True)
    audit=sub.add_parser("reconcile"); audit.add_argument("--inventory",type=pathlib.Path)
    a=parser.parse_args()
    try:
        if a.cmd=="register": register(a)
        if a.cmd=="amend": amend(a)
        if a.cmd=="transition": transition(a)
        if a.cmd=="cross-reference": cross_reference(a)
        count=validate()
        if a.cmd=="reconcile":
            modules={p.stem:p for p in ROOT.glob("*/terms/*.md")}
            unresolved=sorted(k for k,p in modules.items() if "- Registration status: pending-identity" in p.read_text().splitlines())
            expected=set()
            if a.inventory:
                data=json.loads(a.inventory.read_text())
                if not isinstance(data,list) or any(not isinstance(x,str) or not ID.fullmatch(x) for x in data): raise ValueError("invalid inventory")
                expected=set(data)
            print(json.dumps({"registered":count,"unresolved":unresolved,"missing_from_registry":sorted(expected-modules.keys()),"inventory_supplied":bool(a.inventory),"completeness_verified":False},indent=2))
            if expected-modules.keys(): sys.exit(1)
        else: print("Validated",count,"modules")
    except (ValueError,OSError) as e: sys.exit(str(e))
