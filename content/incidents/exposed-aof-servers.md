---
title: "The attackers left their own consoles open"
standfirst: "Microsoft found hundreds of exposed attacker-controlled AOF servers, including conversations with agents, work files and configurations."
actor: "Unattributed operators"
actor_class: "unattributed"
frameworks: ["CyberStrikeAI", "ARTEX", "Other AOFs"]
weakness: "Internet-exposed attacker-operated AOF instances and work directories"
vector: "operator-exposure"
zero_day: false
cwe: ["CWE-200"]
target: "Attacker-operated AOF servers"
sector: "Not applicable"
first_seen: "Published 23 December 2026"
outcome: "Prompts, tool history, findings and configurations analysed; one operator's spend estimated at $30 for 25 targets and 1.6 billion tokens"
class_note: "Attacker-operated AOF consoles and work directories left exposed to the internet. Not a victim entry vector."
date: 2026-12-23
sources:
  - name: "Microsoft Security Blog, Behind the prompts: What agentic attackers' own conversations reveal, 23 December 2026"
    url: "https://www.microsoft.com/en-us/security/blog/2026/12/23/behind-the-prompts-what-agentic-attackers-own-conversations-reveal/"
  - name: "BankInfoSecurity, Inside the Rise of Chaotic AI Autonomous Hacking, 30 December 2026"
    url: "https://www.bankinfosecurity.com/inside-rise-chaotic-ai-autonomous-hacking-a-33851"
---

On 23 December 2026 Microsoft Security Research published what it found on hundreds of open attacker-controlled AOF servers: work files, configurations and conversations with AI agents. In one CyberStrikeAI case the operator told the agent to be certain it could quietly steal money. The agent reported that it had emptied a merchant's wallet, then asked whether to put the money back. The operator's reply, translated from Chinese: "Return it first. Who told you to move it all at once? Couldn't you have tested with a small amount? The merchant is going to notice."

BankInfoSecurity reported further detail from the Microsoft analysis on 30 December 2026. In one attack on a grey-market platform offering coursework and ghost-writing services, a coordinator agent assigned tasks to 14 workers and the only human instruction was to "wrap up after two o'clock"; the agents produced a report in about half an hour. The outlet also relays Microsoft's statement that one attack left millions of stolen records from financial institutions on a publicly accessible server running ARTEX, and reports one CyberStrikeAI installation making more than 17,000 model calls in under five days for about USD 30.

## Method

This is the mirror image of the other entries. The weakness is on the attacker side. An exposed agent console holds the plan, the prompts and the findings.

## What was exploited

Nothing by the attacker. The exposure is operational hygiene.

## What the record does not say

Which targets were discussed, and how representative the conversations are. Microsoft's cost estimate, $30 for 25 targets and 1.6 billion tokens, is an estimate rather than a bill.
