---
title: "Amazon: Cairn agents found and used a zero-day in MONAI Label"
standfirst: "A Chinese-nexus operator pointed Cairn at East Asian universities. In one run the agents found a path traversal in an open-source medical imaging AI app and got root."
actor: "Chinese-nexus actor"
actor_class: "state"
frameworks: ["Cairn"]
weakness: "Path traversal in the datastore upload endpoint of MONAI Label (CVE-2026-133968)"
vector: "cve"
zero_day: true
cwe: ["CWE-22"]
cves: ["CVE-2026-133968"]
cve_age: "new-cve"
cve_published: 2026-11-20
target: "Universities in East Asia outside mainland China; an open-source medical imaging AI application"
sector: "Education; healthcare research"
first_seen: "8–10 September 2026"
outcome: "Root shell on a server through the zero-day; a proxy into a second university network; Redis, SSH and GPU-server attempts failed"
class_note: "Exploited as a zero-day on 8–10 September 2026; the GitHub advisory was published on 18 November 2026 and CVE-2026-133968 on 20 November 2026. The weakness is a path traversal in an upload filename parameter."
date: 2026-09-08
sources:
  - name: "Amazon Threat Intelligence, Chinese-nexus actor's Cairn AI agents found a zero-day on their own, 20 November 2026"
    url: "https://aws.amazon.com/blogs/security/chinese-nexus-actors-cairn-ai-agents-found-a-zero-day-on-their-own/"
  - name: "GitHub advisory GHSA-qc22-rmgc-vg94, published 18 November 2026, and CVE-2026-133968, published 20 November 2026"
    url: "https://github.com/Project-MONAI/MONAILabel/security/advisories/GHSA-qc22-rmgc-vg94"
---

Amazon Threat Intelligence reported on 20 November 2026 on a Chinese-nexus actor's use of Cairn. On 10 September 2026 it found a publicly hosted Cairn instance running without authentication; the operator's prompts were in Simplified Chinese and script timestamps were set to China Standard Time. The campaign targeted IP addresses of universities in East Asia outside mainland China over about 48 hours from 8 September 2026.

## Method

The operator gave the agents a list of targets and the goal "obtain shell access". Agents ran against an unauthenticated Redis instance for about 16 hours and 148 sequential actions, trying replication, sandbox escape, configuration writes and Log4Shell, and against a university GPU server for over 6 hours, testing about 80 usernames and more than 30,000 credential combinations. Neither succeeded. Against an open-source medical imaging AI application, the agents mapped the API, found an upload endpoint with a filename parameter and confirmed path traversal in about 11 minutes. They wrote a Python reverse-shell payload to `sitecustomize.py` and triggered a training API endpoint, which started a new Python process and returned a root shell. The actor later supplied the agents with a proxy into a second university network.

## What was exploited

A path traversal in the application's datastore upload endpoint (`PUT /datastore/image`, `image` parameter), fixed in MONAI Label 0.8.6 and published as CVE-2026-133968 on 20 November 2026. Amazon says the vulnerability had no advisory, fix or database entry when it was used.

## What the record does not say

The number of universities affected, and whether any data was taken. Amazon notified the project maintainers and worked with a government partner to notify the affected organisations.
