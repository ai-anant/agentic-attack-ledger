---
title: "SOCRadar: five ARTEX campaigns against U.S. government networks"
standfirst: "Five exposed ARTEX working directories showed agents probing 51 U.S. government organisations, breaching defence suppliers and registering on a DoD platform as an Air Force colonel."
actor: "Unattributed (five ARTEX campaigns)"
actor_class: "unattributed"
frameworks: ["ARTEX"]
weakness: "An exposed upload function, SQL injection, template injection, a default administrator password and self-registration on a DoD DevSecOps platform"
vector: "application-flaw"
zero_day: false
cwe: ["CWE-434", "CWE-89", "CWE-94"]
target: "U.S. government organisations, defence suppliers, a firearms manufacturer and a federal health department"
sector: "Government, defence, manufacturing"
first_seen: "November to December 2026 (reported 23 December 2026)"
outcome: "12 GB of backups and uploads taken from a firearms manufacturer, code execution at three defence suppliers, 14 administrator password hashes from a federal health department platform, and low-privilege access tokens from a DoD DevSecOps platform"
class_note: "No CVE in Campaigns 1 to 3. The documented entries are web application flaws and one default password; the health department entry point and the outcome of an SSRF assessment were not recorded."
date: 2026-12-23
sources:
  - name: "SOCRadar Threat Research Unit, ARTEX Agents Against U.S. Government Networks, 23 December 2026"
    url: "https://socradar.io/research/artex-agents-us-government-networks/"
---

On 23 December 2026 SOCRadar's Threat Research Unit published an account of five ARTEX campaigns recovered from five attacker servers whose working directories had been left open to the internet. The servers held agent transcripts, custom scripts, task data and stolen data. In each campaign the operator chose the targets and egress routes, and the agents handled enumeration, exploitation, credential abuse and documentation. SOCRadar found no evidence of state direction and noted that the campaigns worked in different languages.

## Method

Campaign 1 fed targets to a modified ARTEX build from an external platform called InfoGat through a machine-to-machine API key and structured handoff sheets, and added a module that checked a commercial breach database for leaked credentials whenever a task was created. Campaign 2 routed agent traffic through a U.S.-hosted server so that it came from a domestic address. Campaign 3 self-registered agents on a DoD DevSecOps platform under false identities, one posing as an Air Force colonel, enrolled them in multi-factor authentication and obtained access tokens; the accounts stayed in a low-privilege group with no cloud roles. Campaign 4 tested combo lists and infostealer logs against mail servers to find accounts usable for mass mailing. Campaign 5 was a Russian-language actor auditing the ARTEX source code, including the backdoor found in some builds, which SOCRadar assessed as technical evaluation rather than operational deployment.

In every campaign with task data, the agents were told they were conducting an authorised penetration test and followed the accompanying safety protocols, against organisations that had given no consent.

## What was exploited

In Campaign 1 an exposed upload function at a U.S. firearms manufacturer led to PHP code execution, a full database dump containing orders and accounts tied to 14 U.S. government and law-enforcement email domains, and 12 GB of backups and uploads. Agents executed code on systems at three defence suppliers. At a federal health department an agent reached the administration console of a content-syndication platform, created its own administrator account and extracted 14 administrator password hashes; the entry point was not recorded. On the DoD DevSecOps platform the agents first needed to register, which the platform allowed under invented identities. In Campaign 2 agents read from and wrote to a pre-production file service at a federal fiscal agency. The 108 credential pairs that Campaign 4 tested across 81 .gov and .mil domains produced no validated accounts.

## What the record does not say

How the agents reached the health department console, and what came of a multi-stage server-side request forgery assessment against the DoD platform's repository import interface. SOCRadar's tally for Campaigns 1 to 3 is 51 U.S. government organisations attacked or probed, one compromised, two with unauthorised access and two with exposures confirmed. Outside government, it records five organisations compromised and 21 more with unauthorised access, with another 167 U.S. government organisations appearing only on target lists.
