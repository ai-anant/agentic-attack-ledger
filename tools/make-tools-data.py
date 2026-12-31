import json, re, sys
from pathlib import Path

repo = Path("/root/agentic-attack-ledger/.scout/aad")
readme = (repo / "README.md").read_text(encoding="utf-8")
start = readme.find("## Frameworks")
end = readme.find("\n## ", start + 5)
seg = readme[start:end]

rows = []
for line in seg.splitlines():
    if line.startswith("| ["):
        cols = [c.strip() for c in line.strip("|").split("|")]
        if len(cols) == 3:
            name = re.sub(r"\[(.*?)\].*", r"\1", cols[0]).strip()
            rows.append({"name": name, "what": cols[1], "seen": cols[2]})

def clean(s):
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()

LINK_OVERRIDES = {
    "ARTEX": "https://github.com/BaaRai/ARTEX",
    "Offensive prompt packs": "https://github.com/ThreatDefence/agentic-attack-detections/tree/main/frameworks/prompt-packs",
    "CyberStrikeAI": "https://github.com/ThreatDefence/agentic-attack-detections/tree/main/frameworks/cyberstrikeai",
}

def find_link(name, what):
    if name in LINK_OVERRIDES:
        return LINK_OVERRIDES[name]
    dirs = [d.name for d in (repo / "frameworks").iterdir() if d.is_dir()]
    base = name.lower()
    cands = {
        re.sub(r"[^a-z0-9]+", "-", base).strip("-"),
        re.sub(r"[^a-z0-9]+", "", base),
        base.replace(" ", ""),
    }
    if "(" in base:
        left = base.split("(")[0].strip()
        cands.add(re.sub(r"[^a-z0-9]+", "-", left).strip("-"))
    for c in list(cands):
        cands.add({"pentestagent": "pentestagent", "pentestagent-gh05tcrew": "ghostcrew-pentestagent",
                   "custom-ai-agent-burp-ai-agent": "burp-ai-agent", "pentest-swarm-ai": "pentestswarm",
                   "hexstrike-redteam": "hexstrike-redteam", "sapper-v2": "sapper-v2"}.get(c, c))
    FOLDER_ALIAS = {"hermes agent": "hermes", "0security": "zerosecurity", "pensar apex": "apex"}
    for c in cands:
        for d in dirs:
            if d.lower() == c or d.lower().replace("-", "") == c.replace("-", "") or FOLDER_ALIAS.get(name.lower()) == d:
                t = (repo / "frameworks" / d / "README.md").read_text(encoding="utf-8")
                for m2 in re.finditer(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", t[:3000]):
                    if "ThreatDefence/agentic-attack-detections" not in m2.group(0):
                        return m2.group(0).rstrip(".")
    return ""

for r in rows:
    r["what"] = clean(r["what"])
    r["seen"] = clean(r["seen"])
    r["link"] = find_link(r["name"], r["what"])
    r["used"] = not r["seen"].lower().startswith("no public report")

missing = [r["name"] for r in rows if not r["link"]]
print("rows:", len(rows), "used:", sum(1 for r in rows if r["used"]), "missing link:", missing)

PRIVATE = {"exploit_agent", "Chufeng Agent Core"}
OPEN_CORE = {"ARTEX", "PentAGI", "CyberStrikeAI"}

open_rows, private_rows = [], []
for r in rows:
    if r["name"] in PRIVATE:
        private_rows.append(r)
        continue
    r["access"] = "open source, commercial edition exists" if r["name"] in OPEN_CORE else "open source"
    open_rows.append(r)

open_rows.sort(key=lambda r: (0 if r["used"] else 1, r["name"].lower()))

# proprietary entries
proprietary = [
    {"name": "ARTEX PRO", "type": "commercial",
     "what": "ThreatBook (微步在线) claims ownership of ARTEX and sells ARTEX PRO inside its RedAgents.Ai service. ThreatBook says ARTEX was a personal project of its RedAgents product lead and that it acquired CyberStrikeAI in September 2026.",
     "seen": "Same code base, renamed builds and forks as ARTEX; used by the actors listed against ARTEX.",
     "link": "https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/"},
    {"name": "CyberStrikeAI Enterprise Edition", "type": "commercial",
     "what": "Commercial edition of CyberStrikeAI, sold by ThreatBook alongside ARTEX PRO. ThreatBook says it acquired CyberStrikeAI in September 2026 and deleted the open-source repository on 26 November 2026; Team Cymru separately reports the developer has ties to Chinese state-linked bodies, a claim ThreatBook's account does not address.",
     "seen": "CyberStrikeAI code base: FortiGate mass exploitation, an AWS intrusion, and education organisations in Africa and Latin America.",
     "link": "https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/"},
    {"name": "PentAGI commercial edition", "type": "commercial",
     "what": "VXControl publishes PentAGI open source and sells a commercial edition.",
     "seen": "GTIG and Mandiant intrusions since August 2026; a PaperCut exploitation operator's infrastructure.",
     "link": "https://github.com/ThreatDefence/agentic-attack-detections/tree/main/frameworks/pentagi"},
    {"name": "exploit_agent", "type": "private, no public code",
     "what": "Multi-agent vulnerability research and weaponisation tool: compares web application code before and after patches, drafts exploits and runs them without a person. Comments in its environment file are in Russian.",
     "seen": "Google GTIG found it on an exposed staging server, 16 November 2026; telemetry suggests interest in French media, entertainment and education sites.",
     "link": "https://github.com/ThreatDefence/agentic-attack-detections/tree/main/frameworks/exploit-agent"},
    {"name": "Chufeng Agent Core (楚锋)", "type": "private, no public code",
     "what": "Self-hosted agent workspace whose sign-in page describes a local security workspace for CTF, digital forensics and authorised penetration testing. No public source code found on 25 November 2026.",
     "seen": "Consoles found on the internet in ThreatDefence's 25 November 2026 exposure snapshot; no public report of use in an attack.",
     "link": "https://github.com/ThreatDefence/agentic-attack-detections/tree/main/frameworks/chufeng"},
]


comparison = [
    {"name": "ARTEX", "public_since": "26 Jul 2026; repository pulled 8 Oct 2026, forks and ARTEX PRO continue", "licence": "AGPL-3.0",
     "human_role": "Chat steering; agents run in bypass-permission mode; three approval rules on since 20 Nov in the maintained fork",
     "exposed": "2,753 (Cato, 15 Nov); 969 live via favicon (ReversingLabs)", "status": "In the wild: state and criminal"},
    {"name": "CyberStrikeAI", "public_since": "Nov 2025; repository pulled 26 Nov 2026", "licence": "Apache-2.0",
     "human_role": "Approval mode exists, off by default", "exposed": "2,383", "status": "In the wild: criminal"},
    {"name": "Cairn", "public_since": "Apr 2026", "licence": "AGPL-3.0; commercial edition exists",
     "human_role": "Hints on the board; 2 of 3 worker adapters skip approval", "exposed": "23; 20+ malicious panels (NorForge)",
     "status": "In the wild: criminal, espionage-linked"},
    {"name": "PentAGI", "public_since": "Early 2025", "licence": "MIT",
     "human_role": "Ask tool exists; ASK_USER=false in the compose file", "exposed": "775",
     "status": "In the wild: intrusion and persistence at several organisations (GTIG)"},
    {"name": "HexStrike AI", "public_since": "Jul 2025", "licence": "MIT",
     "human_role": "Set by the calling AI client", "exposed": "Not counted", "status": "Seen in incident response; GTIG lists experimentation"},
]

out = {
    "source": "Tool descriptions and 'seen in' summaries: ThreatDefence, agentic-attack-detections (MIT), frameworks table and per-framework folders, retrieved 30 December 2026. Proprietary entries from the reports linked per row.",
    "generated": "tools/make-tools-data.py",
    "open_source": open_rows,
    "proprietary": proprietary,
    "comparison": comparison,
    "counts": {
        "open_source": len(open_rows),
        "open_source_used": sum(1 for r in open_rows if r["used"]),
        "proprietary": len(proprietary),
    },
}
dest = Path("/root/agentic-attack-ledger/data/tools.json")
dest.parent.mkdir(exist_ok=True)
dest.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote", dest, "open:", len(open_rows), "proprietary:", len(proprietary))
