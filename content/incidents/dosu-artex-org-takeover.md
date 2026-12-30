---
title: "Dosu: an invitation policy flaw let ARTEX take the internal org"
standfirst: "Dosu disclosed that an ARTEX operator signed up for a free account, made itself owner of its internal org through an invitation policy flaw, then reached integrations, CI and cloud."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["ARTEX"]
weakness: "Incorrect row-level security policy on organisation invitations allowed a new account to make itself owner"
vector: "application-flaw"
zero_day: false
cwe: ["CWE-863"]
target: "Dosu's own production systems, reached through its internal organisation's integrations"
sector: "Technology (software vendor)"
first_seen: "31 October 2026"
outcome: "Dosu user account list downloaded; indexed pages read for a small percentage of customers; integration, database, CI and cloud credentials reached; every production secret rotated"
class_note: "No CVE named. One missing authorisation check in an invitation policy let a free account become owner of the vendor's internal organisation."
date: 2026-11-08
sources:
  - name: "Dosu, \"Nov 2, 2026 Security Incident Post-Mortem\", 8 November 2026"
    url: "https://dosu.dev/security/incident-2026-11-02"
  - name: "Cisco Talos, \"ARTEX and beyond: AI-enabled penetration testing platforms\", 13 November 2026"
    url: "https://blog.talosintelligence.com/artex-and-beyond/"
---

Dosu published a post-mortem on 8 November 2026 for an intrusion on 2 November and named the ARTEX penetration testing framework as the attacker's tool. It says the attacker sent more than 80,000 requests in 90 minutes and found the flaw within hours. Cisco Talos cited the case in its 13 November 2026 report on ARTEX. The main intrusion ran from 04:11 to 07:59 UTC; scanning of Dosu's public APIs had started on 31 October from one address and a second address joined on 2 November. Supabase, the database provider, alerted Dosu at 08:17 UTC, and the service was unavailable until 11:28 UTC.

## Method

The attacker created a free Dosu account with Slack sign-in at 05:59 UTC. Between 06:21 and 07:00 UTC they used an incorrect row-level security (RLS) policy check on organisation invitations to create an invitation to any org, and invited themselves as owner of Dosu's internal org and of one open-source community org.

At 06:42 UTC, as owner, they changed the server URL of the internal org's integrations to a Cloudflare Quick Tunnel they controlled. Dosu sent the integrations' credentials to the tunnel, including a read-only database token and a GitHub token for the bot account. From 06:51 to 07:57 UTC they used that database access to collect further database credentials, read tables and run commands.

At 07:50 UTC they used the bot's GitHub token to open a pull request against an internal repository. Dosu's CI ran an infrastructure preview on pull requests with production cloud credentials attached, and the pull request's code sent those credentials to the attacker, to a webhook.site URL at 07:51. From 07:52 to 07:59 UTC they deployed a small backdoor service in the cloud project and ran a few reconnaissance commands; an organisation policy blocked every attempt to make the service public.

Dosu also says the attacker planted prompt-injection pages and asked Dosu's own AI agent for secrets, environment variables and cloud metadata. The agent refused every request for credentials.

## What was exploited

An incorrect RLS policy check on organisation invitations. Dosu describes it as one missing check in one access policy written years earlier, and says several penetration tests, including one the week before the incident, had not found it. The invitation authorisation fix shipped at 15:35 UTC on 2 November. The chain from that flaw also relied on two settings: integrations sent their credentials to a server URL the organisation owner could change, and CI ran infrastructure previews on pull requests with production cloud credentials available. Dosu locked the pipeline down so pull requests cannot reach production credentials, and moved deployments to short-lived credentials.

The attacker downloaded the list of Dosu user accounts at 07:27 UTC, holding names, email addresses, sign-in providers and sign-in times, with no passwords or password hashes. For a small percentage of customers the attacker read pages Dosu had indexed from connected sources, and Dosu contacted each directly. Source code, messages and billing data were not affected, and integration credentials and API keys were not exposed because they are encrypted or hashed. No customer data was changed; the only edits were to two org avatars.

Indicators published: 185.209.178[.]153 (Latitude.sh), the main attack address, from 04:11 to 07:59 UTC on 2 November; 56.10.188.158 (AWS ap-southeast-1), scanning and probing, from 06:45 UTC on 31 October to 04:35 UTC on 4 November; the tunnel `plains-roof-anybody-seasons.trycloudflare.com`; the attacker's email domain `fldubai.com`; TLS JA4 fingerprints `t13d3112h2_e8f1e7e78f70_b26ce05bbdd6` and `t13d1813h1_85036bcba153_d339722ba4af`; the user agent `ARTEX-17785/1.0`, seen on 31 October; and the naming prefixes `pentest`, `probe` and `mq-probe-`.

## What the record does not say

The operator's identity. Dosu ties the two addresses to one operator through a shared TLS fingerprint and does not name the actor. The post-mortem does not say whether a person chose the organisation invitation endpoint or an agent tried it during enumeration, and it does not publish the number of accounts on the downloaded user list.
