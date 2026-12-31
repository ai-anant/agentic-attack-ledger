---
title: "Elastic: CyberStrikeAI across four AWS accounts"
standfirst: "A CyberStrikeAI server used credentials from eight AWS identities in four accounts over 16 days, and the CloudTrail record held 78 alerts, none above medium severity."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["CyberStrikeAI"]
weakness: "Stolen IAM user credentials and EC2 instance role credentials used from an external address"
vector: "valid-credential"
zero_day: false
cwe: ["CWE-522"]
target: "Four AWS accounts (aliased A to D)"
sector: "Not recorded"
first_seen: "30 September 2026"
outcome: "Eight identities used from one server; 58 EC2 user data reads including 56 in 141 milliseconds; secrets read and one SSM SendCommand sent"
class_note: "No CVE. The credentials were already valid, and the report does not establish how the instance role credentials were taken from the instances."
date: 2026-11-13
sources:
  - name: "Elastic Security Labs, 56 AWS API calls in 141 milliseconds: Inside an AI-run intrusion, 13 November 2026"
    url: "https://www.elastic.co/security-labs/threat-command/cyberstrikeai-aws-cloudtrail-intrusion"
  - name: "Elastic Security Labs, How we traced an AWS intrusion to three CyberStrikeAI hosts, 28 December 2026"
    url: "https://www.elastic.co/security-labs/threat-command/cyberstrikeai-aws-intrusion-infrastructure"
---

Elastic Security Labs reported on 13 November 2026 that a server running CyberStrikeAI used credentials from eight AWS identities across four accounts between 30 September and 16 October 2026. The CloudTrail record held 78 alerts, all of them medium or low severity.

## Method

The server at 43[.]240[.]29[.]11, hosted by SonderCloud in Hong Kong, called GetCallerIdentity on four IAM users across three accounts within 51 minutes, three of those calls in the same second, and called GetSessionToken twice on one user for temporary credentials. The main activity came from an EC2 instance role: it read one value from Secrets Manager, fetched the user data of one instance, then made 56 userData requests in 141 milliseconds, about 2.5 milliseconds per call. All 57 user data calls that day came from the same assumed-role session.

On 1 and 2 October the server revalidated credentials and read more secrets, including from a second instance role in a non-production environment. On 2 October it read an encrypted SSM parameter with the decryption flag and issued an SSM SendCommand 29 seconds later. The audit log records that a command was sent but not what it did or whether it succeeded. After 14 quiet days the server returned on 16 October and revalidated credentials in two earlier accounts and one new account.

Six Elastic detection rules fired. The largest, AWS EC2 User Data Retrieval for EC2 Instance, produced 58 alerts. Elastic attributes the server to CyberStrikeAI from a self-signed certificate issued on 15 September 2026 and a scan record of the console on port 8080 the day before the first alert. The report says the timing and bursts match an agentic platform working through a list, and that the data alone does not prove an LLM made the decisions.

## What was exploited

Credentials for five IAM users and three EC2 instance role sessions were used from an external address. Role sessions named after EC2 instance IDs indicate the credentials came from instance profiles, taken from the instances by a route the report does not establish. Non-production roles and secrets gave a second foothold. No CVE is involved.

## What the record does not say

The victim organisations, how the credentials were obtained, and what the SSM command did.

A follow-up on 28 December 2026 tied the address to two neighbours in the same /24 that served CyberStrikeAI, ARTEX and PentAGI, and counted 989 hosts on Shodan with CyberStrikeAI in the page title.
