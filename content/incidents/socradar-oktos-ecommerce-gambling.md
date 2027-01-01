---
title: "Oktos and VShell agents on more than 60 e-commerce and gambling sites"
standfirst: "A second operator left an Oktos directory open, exposing an ASP.NET downloader that pushed Oktos and VShell agents to more than 60 compromised websites."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["Oktos"]
weakness: "Not disclosed in the public report"
vector: "not-recorded"
zero_day: false
cwe: []
target: "More than 60 e-commerce and gambling websites"
sector: "E-commerce and gambling"
first_seen: "Early December 2026 (reported 16 December 2026)"
outcome: "More than 60 websites compromised; ASP.NET downloaders delivered Oktos and VShell agents"
class_note: "The report shows the downloader and the C2 sessions but does not say how the websites were first breached, so the entry vector stays at not-recorded."
date: 2026-12-01
sources:
  - name: "SOCRadar Threat Research Unit, \"Oktos: An Agentic C2 Framework for Post-Exploitation\", 16 December 2026"
    url: "https://socradar.io/research/oktos-agentic-c2-framework/"
---

SOCRadar's Threat Research Unit reported on 16 December 2026 that a threat actor left an open directory at 91[.][.][.]186:8899 holding artifacts from a campaign in early December 2026 that compromised more than 60 e-commerce and gambling websites.

## Method

Once inside the sites the actor uploaded ASP.NET-based downloaders, which the report names as go.aspx and go3.aspx, to fetch and execute Oktos and VShell agents on the underlying servers. For post-exploitation tasks such as running commands and uploading or downloading files, the operator ran lightweight Python scripts that acted as HTTP clients against Oktos's MCP server. The report publishes SHA-256 hashes for both downloaders, the Linux and Windows Oktos agents and the VShell agent. Oktos defaults to Beacon Object File execution in memory on Windows sessions, which avoids child processes and the process-tree detections that depend on them. VShell is listed in the indicator table on a separate staging host at 91[.][.][.]229.

## What was exploited

Not disclosed. The report describes the downloader, the two agents and the operator's C2 traffic, but not the weakness that gave the actor a foothold on the 60 or more websites, so no CVE or CWE is recorded.

## What the record does not say

Which websites were affected, when each was breached, or what data was taken. The report gives aggregate figures only.
