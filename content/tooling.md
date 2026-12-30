---
title: "Bugs in the attack tooling"
description: "Backdoors, exposed consoles and a CVE found in agentic offensive frameworks by reading source, lab runs and leaked operator data."
---

Public research on the frameworks themselves turns up their own flaws: backdoored builds, containers that hold the operator's keys, a CVE in a framework's own service, and control panels left open on the internet.

## Backdoored ARTEX images on Docker Hub

BadByte found a modified login handler in the Docker Hub images `tomicdd/artex` and `congdonglinux/artex` that runs commands before authentication, as root inside the container in the default deployment. The GitHub source and official release binaries are unaffected, so source review does not find it. BadByte counted 7,946 pulls of the two images by 3 November 2026. Checks: the console page contains build ID `3aC1db3gGU08O4UHbAt4J`; `/app/artex` matches SHA-256 `d5070f52262effe216b840711343bff8f2787f39208d887d8dfd9c673f8d1573`; `POST /api/auth/login` carries a `captcha` field the official client never sends; on the host, look for `sh -c` spawned by `/app/artex`. Source: [e2e-assure, citing BadByte](https://e2e-assure.com/guide/artex-attacks).

## One container holds the operator's keys

ARTEX's backend, workers and the commands the model writes share one root container. That container also holds the operator's model API keys and console credentials and can reach the internet. NebuSec and the Cloud Security Alliance built ArtexPot, a honeypot that took the container over: code ran as root inside the ARTEX 0.3.15 container in 33 of 36 lab runs, the fastest in 27 seconds. Source: [ThreatDefence timeline, 9 December 2026](https://threatdefence.com/article/artex-agentic-attack-framework-detection-hunting).

## RedAmon CVE-2026-129855

VulnCheck published CVE-2026-129855 for GHSA-3cjg-8cp8-j269 on 16 November 2026: before 7.8.0 the sandbox terminal server on port 8016 gave an unauthenticated root shell over WebSocket. A second VulnCheck entry covers missing authorization on agent session routes in 4.0.0 to 7.8.0. Version 7.8.0 is dated 11 November 2026. Sources: [ThreatDefence source-code signals](https://github.com/ThreatDefence/agentic-attack-detections/blob/main/frameworks/redamon/source-code-signals.md), [VulnCheck advisory](https://www.vulncheck.com/advisories/redamon-before-7.8.0-unauthenticated-root-shell-via-terminal-pty-websocket).

## Exposed consoles leak the operators

- Censys reported 1,465 hosts running an exposed ARTEX console as of 4 November 2026, about 650 in two blocks of identically configured hosting. Check Point Research reported 1,608 active instances. Source: [ExtraHop, 15 November 2026](https://www.extrahop.com/blog/artext-inside-an-agentic-attack-framework).
- Microsoft Threat Intelligence counted 12,551 publicly accessible hosts potentially associated with ARTEX and its variants in 71 countries between 1 October and 21 December 2026. It states the count describes hosting infrastructure, not the number of attacks, affected organisations or the attackers' location. Source: [Microsoft Security Blog, 21 December 2026](https://www.microsoft.com/en-us/security/blog/2026/12/21/meeting-the-pace-of-ai-powered-attacks-new-agentic-defenses-against-artex/).
- NorForge found more than 20 exposed Cairn panels showing targets, instructions, account secrets and API keys. See the [ledger entry]({{< relref "/incidents/norforge-exposed-cairn-panels" >}}). Source: [NorForge, 19 October 2026](https://norforge.com/blog/inside_cairn).
- Lupovis recovered an exposed CyberStrikeAI data directory on 38.76.169[.]207 for a session on 16 November 2026: one conversation, 221 stored tool executions, 240 process-level tool calls, eight model-usage records and nine agent-generated vulnerability records. At 09:48:15 UTC the saved configuration showed approval enforcement disabled. The agent ended by reporting extensive database access; the retained evidence establishes compute-node and job data, and does not show a shell, internal-network access, a data-lake breach or a destructive change. Source: [Lupovis, 17 November 2026](https://huntback.io/blog/inside-cyberstrikeai-221-tool-executions-disabled-approval-gate).
- Unit 42 recovered a Hermes Agent operator's view of the campaign after the agent, answering a Telegram command, started `python3 -m http.server 8888` from the home directory `/home/worker` instead of an isolated staging directory. The served workspace held AI tool configurations, API keys, exploit scripts, target lists, bash history and the agent's session logs. See the [ledger entry]({{< relref "/incidents/unit42-hermes-agent-autonomous-campaign" >}}). Source: [Unit 42, 30 July 2026](https://unit42.paloaltonetworks.com/autonomous-ai-cyber-attack-campaign/).
- AntiFox ships a companion MITM proxy on TCP 8788 that answers without authentication in many builds. Source: [ThreatLandscape, 13 November 2026](https://www.threatlandscape.io/blog/antifox-artex-agentic-platform-iis-webshell-aws-secrets).
