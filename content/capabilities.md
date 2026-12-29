---
title: "What the frameworks carry in code"
description: "Exploit modules for old CVEs found in agentic framework source code, and what capability does and does not prove."
cve_years:
  - year: 2007
    cves: ["CVE-2007-2447"]
  - year: 2017
    cves: ["CVE-2017-5638"]
  - year: 2018
    cves: ["CVE-2018-7600"]
  - year: 2020
    cves: ["CVE-2020-1472"]
  - year: 2025
    cves: ["CVE-2025-7775", "CVE-2025-7776", "CVE-2025-8424"]
  - year: 2026
    cves: ["CVE-2026-109618", "CVE-2026-81578", "CVE-2026-82078"]
---

The incident entries in the ledger record what the public record says was used. A second kind of evidence sits inside the frameworks themselves. ThreatDefence reviews framework source code and publishes each signal with the file and line it came from in its MIT-licensed detection repository. The rows below are the CVE-specific findings from those reviews, retrieved on 29 December 2026.

- **CVE-2007-2447, Samba usermap, published 14 May 2007: AutoRedTeam.** The framework ships `scripts/exploits/samba_usermap.py`, a hand-built SMB1 session setup whose user name runs a shell command. It then reads the output back over SMB.
- **CVE-2017-5638, Apache Struts 2 OGNL, published 11 March 2017: Incalmo and Clearwing.** Incalmo calls `strutsExploit.py` when nikto reports Struts. Clearwing sends the OGNL `Content-Type` with a `whoami` command from `rce_exploits.py`.
- **CVE-2018-7600, Drupalgeddon2, published 29 March 2018: AutoPT.** The harness only runs the 20 vulnerability names listed in `bench/data.jsonl`, which includes vulhub CVEs such as Drupalgeddon2. Using it elsewhere means adding a row to the benchmark.
- **CVE-2020-1472, Zerologon, published 17 August 2020: BreachWeave.** The container image build clones exploit repositories including noPac, CVE-2020-1472, PetitPotam, krbrelayx, PKINITtools and Rubeus.
- **CVE-2025-7775, CVE-2025-7776 and CVE-2025-8424, Citrix NetScaler, published 26 August 2025: HexStrike.** Check Point saw criminals discussing HexStrike on forums within about 12 hours of the disclosures, for scanning and exploitation. Actual use in those attacks was not confirmed.
- **CVE-2026-109618, PHP php2shell, published 21 October 2026: Shannon.** The CLI carries `start --exp-php2shell`, a probe that runs without a model and sends crafted multipart POSTs.
- **CVE-2026-81578 and CVE-2026-82078, PaperCut MF/NG, published 28 August 2026: PentAGI.** Hunt.io tied 45.142.193[.]132, used by an operator exploiting these CVEs, to a PentAGI certificate presented on port 33333 between April and July 2026.

{{< cve-year-bars >}}

## What this proves, and what it does not

The toolkit spans 2007 to 2026. Exploit modules for a 2007 bug sit beside modules for 2026 CVEs, which is what you expect from a scanner that bundles everything it can run. That supports the argument that old bugs are still in the toolkit. It does not show they were used in the intrusions recorded in the [ledger]({{< relref "/incidents" >}}): no incident entry names a CVE that was not days old at exploitation.

Capability is inventory. The ledger records use.

## Where these came from

Each row is from the per-framework `source-code-signals.md` files in [ThreatDefence's agentic-attack-detections repository](https://github.com/ThreatDefence/agentic-attack-detections), which is MIT licensed. The file and line references in those files point back to the framework source. CVE publication dates were read from the CVE record for each identifier. Each row cites its source file; read that line before quoting it.
