---
title: "AntiFox (renamed ARTEX) on an IIS server"
standfirst: "Arctic Wolf linked AntiFox, a renamed ARTEX build, to an intrusion where an IIS web shell read web.config secrets and stolen AWS keys reached a production secret."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["AntiFox"]
weakness: "IIS web shell, secrets stored in web.config, AWS keys with production reach"
vector: "exposed-secret"
zero_day: false
cwe: ["CWE-798"]
target: "Not named in the public summary"
sector: "Not named in the public summary"
first_seen: "Reported 10 November 2026"
outcome: "AWS keys taken from web.config used for broad enumeration that read a production secret"
class_note: "Secrets readable from web.config on an IIS host. How the web shell was placed is not in the summary."
date: 2026-11-10
sources:
  - name: "ThreatDefence, ARTEX Agentic Attack Framework: Detection and Hunting (timeline), updated 9 December 2026, summarising Arctic Wolf Labs, 10 November 2026"
    url: "https://threatdefence.com/article/artex-agentic-attack-framework-detection-hunting"
---

Arctic Wolf Labs reported on 10 November 2026 an intrusion tied to AntiFox, described by ThreatDefence as a renamed and separately maintained build of ARTEX 0.1.1. The public timeline summary is thin but specific: an IIS web shell read secrets from web.config, and the AWS keys found there were used for broad enumeration that read a production secret.

## Method

Web shell on IIS, configuration secrets, cloud enumeration, production secret.

## What was exploited

The secrets were stored where the web server could read them. Nothing here is a new vulnerability class. A web shell and a configuration file did what they have always done.

## What the record does not say

How the web shell got there. The summary starts after the shell exists.
