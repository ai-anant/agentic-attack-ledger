---
title: "Unit 42: ARTEX prompts captured by AI decoys"
standfirst: "Unit 42 ran decoys posing as exposed Ollama servers. An ARTEX operation added them as model backends and sent 616 task prompts, including agents' reports from other targets."
actor: "Unattributed"
actor_class: "criminal"
frameworks: ["ARTEX"]
weakness: "Default and weak passwords, a leaked payment key and SQL injection in small shops and finance systems"
vector: "application-flaw"
zero_day: false
cwe: ["CWE-522", "CWE-89"]
target: "Small online shops and card platforms, a company finance system and an online mall"
sector: "Retail, financial services"
first_seen: "26 October to 2 December 2026"
outcome: "616 task prompts captured; agent-reported results from other targets include a payment provider's merchant private key leaked by an unauthenticated redirect, a finance system opened with a default password and 46 bank account records read, and a working SQL injection on an online mall"
class_note: "No CVE named. The reported entry points are a default password, a payment key exposed by an unauthenticated redirect and SQL injection in web applications."
date: 2026-12-21
sources:
  - name: "Unit 42 timely threat intel, ARTEX Agent Prompts and Attacks, 21 December 2026"
    url: "https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-21-ARTEX-agent-prompts-and-attacks.txt"
---

Unit 42 published on 21 December 2026 an account of decoys that present themselves as exposed Ollama inference servers. From 26 October to 2 December 2026 an ARTEX operation added the decoys to its pool of model backends and sent its agents' prompts to them; the activity was ongoing at publication. Unit 42 attributes it to attackers using ARTEX with high confidence. The prompts refer to an `ARTEX_UA` variable, the multi-agent design and proxy use are consistent with the FBI FLASH of 13 November 2026, and the agent roles match published descriptions of ARTEX.

## Method

The prompts carry the working memory of the operation: the task goal, each agent's system prompt, excerpts of the knowledge graph and the agents' own reported results. A human operator sets a goal and a scope. A planner reads a graph overview and writes intents, one sentence each, and wakes when the graph changes or a heartbeat fires. Workers take one intent each and run tools through rotating proxies, writing facts and findings back to a shared graph. A compressor merges related nodes into digests, a context-summary step compacts long sessions, and every model call passes through a gateway to a pool of backends.

Unit 42's decoys replied and their answers returned in later prompts as a worker's conclusion and in knowledge-graph summaries. After about 18 hours only quality checks arrived, such as a request to reply with the single word PONG. The replies failed, and task prompts stopped.

## What was exploited

The task brief named default and weak administrator passwords, IDOR, privilege escalation, payment abuse, SQL injection, file read and upload, deserialisation and leaked secrets such as payment keys. The decoys carried out no attacks; the results below were reported by agents against other targets in the same operation.

- An online shop leaked its payment provider's application private key in an unauthenticated redirect. The agent confirmed the key was valid and did not test it against the provider.
- A default password opened a company finance system. The agent read every module, including 173 inventory items and 46 company bank account records.
- An anonymous SQL injection worked on an online mall after the agent split a keyword to get past a filter, as `selhavingect`, with error-based and boolean-blind extraction. It searched the database, including 27 finance, payment, refund and logistics tables, and found no card codes. Reading server files through the injection was its next planned step.

## What the record does not say

Which shops, platforms and finance systems were involved, or whether the merchant key was ever used. Unit 42 records the priority as administrator or server access first, then card codes, orders and user data, then price manipulation.
