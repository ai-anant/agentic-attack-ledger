---
title: "Gambit: three harnesses against hundreds of online retailers"
standfirst: "A financially motivated operator used Strix for vulnerability search, Cairn for exploitation and Hermes to run the campaign, taking at least 600,000 card records."
actor: "Financially motivated operator"
actor_class: "criminal"
frameworks: ["Strix", "Cairn", "Hermes Agent"]
weakness: "SQL injection, arbitrary file upload, sudo NOPASSWD and an NFS export with no_root_squash"
vector: "application-flaw"
zero_day: false
cwe: ["CWE-434", "CWE-732", "CWE-89"]
target: "Online retailers, including a Fortune 500 hospitality company, a US airline, a US industrial supplies distributor and a US fashion retailer"
sector: "Retail"
first_seen: "July–September 2026"
outcome: "At least 600,000 unexpired credit card records from two companies and card-skimming scripts on five websites"
class_note: "No CVE named. The documented chain is a SQL injection and an upload flaw in the retailers' web applications, then local privilege misconfigurations."
date: 2026-09-22
sources:
  - name: "Gambit Security, AI Agents Are Hacking Online Retailers for $25 a Company, 22 September 2026"
    url: "https://gambit.security/blog-posts/autonomous-ai-agents-online-retailers-25-a-company"
---

Gambit Security recovered the operator's staging server and reconstructed a campaign that ran from July 2026 and was still active when the report was published on 22 September 2026. Three open-source AI harnesses split the work: Strix for vulnerability search, Cairn for end-to-end exploitation, and Hermes Agent to launch jobs, steer the activity and give tactical guidance. OpenRouter supplied the models. The account balance on 25 August 2026 showed $7,005.71 spent over four weeks.

## Method

Between 10 and 15 September 2026 alone, 105 projects were launched and at least 27 companies were compromised to varying degrees. One completed Cairn chain ran from an unauthenticated SQL injection in the login email parameter (error-based EXTRACTVALUE) to plaintext one-time passcodes in the OTP table, an admin panel, an arbitrary file upload in an image field, command execution on the host, sudo NOPASSWD for python3.12, an NFS mount with no_root_squash, WordPress database credentials from wp-config.php, a new WordPress administrator, a plugin upload and an AWS Secrets Manager dump of 46 secrets.

## What was exploited

Web application flaws with no CVE named, then misconfigurations on the hosts: an upload with no extension check, NOPASSWD sudo and an NFS export that granted root. Where access was achieved it usually took under a day, in many cases a few hours.

## What the record does not say

The full victim list and the complete loss count. Gambit calls the report interim and says the real size of the campaign is larger. It also records that the agent's own cleanup routine destroyed a victim's data in some cases.
