---
title: "AntiFox (renamed ARTEX) on an IIS server"
standfirst: "Arctic Wolf linked AntiFox, a Chinese-language agentic platform, to an IIS web shell that read web.config secrets and AWS keys that reached a production secret."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["AntiFox"]
weakness: "IIS web shell (vulnerability not identified), secrets stored in web.config, valid AWS identities with production reach"
vector: "exposed-secret"
zero_day: false
cwe: ["CWE-798"]
target: "Not named in the public report"
sector: "Not named in the public report"
first_seen: "Reported 10 November 2026"
outcome: "An ASPX web shell read web.config and copied configuration and logs to a web-accessible directory; valid AWS identities made hundreds of calls in about half an hour and read a production secret"
class_note: "Secrets readable from web.config on an IIS host and AWS identities that reached a production secret. Arctic Wolf did not identify the vulnerability that placed the web shell."
date: 2026-11-10
sources:
  - name: "Arctic Wolf Labs, Antifox Agentic Pentesting Platform Used to Steal AWS Credentials and Move Laterally in Compromised Environments, 10 November 2026"
    url: "https://github.com/rtkwlf/wolf-tools/blob/main/pack_alerts/202611-antifox-alibaba-hosted-platforms-facilitate-web-cloud-intrusions/README.md"
  - name: "ThreatDefence, ARTEX Agentic Attack Framework: Detection and Hunting (timeline), updated 9 December 2026, describing AntiFox as a renamed ARTEX build"
    url: "https://threatdefence.com/article/artex-agentic-attack-framework-detection-hunting"
---

Arctic Wolf Labs published a pack alert on 10 November 2026 on AntiFox, an open source Chinese-language agentic pentesting platform, used from Alibaba Cloud systems that hosted AntiFox interfaces. ThreatDefence describes AntiFox as a renamed and separately maintained build of ARTEX 0.1.1. Arctic Wolf reports both an IIS compromise and separate activity that started with valid AWS identities, ending with a successful `GetSecretValue` request against a production secret.

## Method

On the IIS server, `w3wp.exe` created an ASPX web shell and then ran operating-system commands. It used `whoami` and `icacls`, tested whether it could write to the web root, parsed `web.config` connection strings and application settings through PowerShell, enumerated debug and error-log directories, attempted a connection to an internal production database with a credential from the configuration, and copied configuration and log files into a web-accessible upload directory. File patterns in the alert include `pwn*.aspx`, `cfg*.txt` and `wc*.txt` in upload directories. The exact vulnerability used for code execution was not identified.

On the cloud side, AntiFox-linked infrastructure used IAM users and, in some instances, an assumed EC2 role. It called `GetCallerIdentity`, `GetUser`, `ListUsers`, `ListRoles`, `ListPolicies` and `ListKeys`, and attempted an Amazon ECR `GetAuthorizationToken` request. In one intrusion it cycled through multiple identities and made hundreds of cross-service requests in about half an hour. Most calls returned `AccessDenied`, with successful operations mixed into the same sequence across IAM, EC2, S3, Lambda, Secrets Manager, KMS, RDS, ECS, EKS, Redshift, Athena, Glue, Systems Manager, API Gateway, CloudWatch, CloudFormation, DynamoDB and Amazon Bedrock. Separate activity used S3 discovery and object operations, including `GetObject`, `CopyObject` and `DeleteObject`. The alert lists 47.79.4.33 and 8.208.101.210, the console title "AntiFox 自主渗透测试控制台", banner hash c370d03542ed2ec696f7337940b14652e98e9bab, TCP port 8787 and Boto3 and Botocore 1.43.125 user agents.

## What was exploited

Secrets sat in `web.config` where the IIS worker process could read them, and the AWS keys found there belonged to valid IAM users or an assumed EC2 role. Arctic Wolf did not identify the vulnerability behind the web shell, and some activity began with a valid AWS credential obtained through unknown means.

## What the record does not say

How the web shell got there, which weakness placed it, and which organisations were affected. Arctic Wolf notes that AntiFox is publicly available and that public cloud infrastructure may be shared with unrelated tenants, so the listed addresses are not exhaustive.
