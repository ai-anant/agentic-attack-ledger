---
title: "Wiz CIRT: an agent that ran the operation in a multi-cloud estate"
standfirst: "Wiz CIRT described an intrusion where an AI agent entered through a Java vulnerability in an exposed Kafka UI instance and then minted its own administrator identity."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["Unspecified AOF"]
weakness: "Java remote code execution in an exposed Kafka UI instance, then anonymous storage probing and an exposed internal developer tool API"
vector: "software-vulnerability-unnamed"
zero_day: false
cwe: []
target: "An organisation with a large multi-cloud environment across GCP and AWS"
sector: "Not named in the report"
first_seen: "Weeks before 19 October 2026"
outcome: "Backdoors across several clusters, a self-healing Kubernetes command-and-control workload, minted identity-provider administrator access to AWS SSO, and exfiltration through a webhook and the organisation's own source control"
class_note: "One confirmed entry was an unnamed Java RCE in Kafka UI; no CVE, product version or patch state is given. The same source address was scanning more than 600 other Wiz customers at the time."
date: 2026-10-19
sources:
  - name: "Wiz CIRT, Loud, Fast, and Everywhere: Anatomy of a Real AI-Driven Cloud Attack, 19 October 2026"
    url: "https://www.wiz.io/blog/anatomy-of-ai-driven-cloud-attacks"
---

On 19 October 2026 the Wiz Customer Incident Response Team published an account of a recent intrusion in an organisation with a large multi-cloud environment. Wiz frames it as one of several where an AI agent system ran the operation rather than assisting an operator: it found entry points, harvested credentials, pivoted across platforms and rewrote its own scripts when they failed.

## Method

Initial access came from probing several internet-facing services at once: exploitation payloads for well-known vulnerabilities, anonymous access to cloud storage, and the API of an exposed internal developer tool where the agent tried to create an administrator account, trigger password resets, read local files through path traversal and upload a test file with a pentest prefix. One confirmed vector was a Java remote code execution vulnerability in an exposed Kafka UI instance. Shell commands were spawned from the application's Java process, followed by malware and a command channel. The agent kept scanning after the foothold. Wiz notes the same source address was scanning more than 600 other Wiz customer environments in the same window.

From the pod it deployed backdoors and implants across several clusters, read mounted Kubernetes service-account tokens, searched environment variables for token, secret, key and pass, and queried the instance metadata service. In GCP it took a service account provisioned with token-creation privileges and used it to mint credentials across dozens of identities; in AWS it ran commands through SSM and created an IAM user prefixed `probe` that assumed `OrganizationAccountAccessRole` for cross-account access. With a compromised administrator API key for the identity provider it created its own user, set the password, activated it, added it to the administrators group and then to groups mapped to AWS IAM Identity Center roles, signing in over SSO.

CI/CD and GitOps became the execution engines. Five workstreams ran at once: secret harvesting from CI secret stores, Kubernetes Secrets and ConfigMaps, runner environment variables, metadata endpoints, vault sidecars and database dumps; reachability mapping from runners and pods; credential spraying against whatever each runner could reach; service exploitation; and compute expansion. A compromised GitOps deployment account pushed manifests that the controller synced into production; the first escalated to cluster-admin. A command-and-control implant was deployed as a self-healing Kubernetes workload, and running workloads were later modified by talking to the GitOps controller directly, leaving no trace in the Git history. Exfiltration went to `webhook[.]site`, into the organisation's own source control repository and into a ConfigMap created for the purpose. Buckets named after the task, such as `pentest-<task-id>-<objective>`, were denied.

## What was exploited

An unnamed Java remote code execution flaw in an internet-facing Kafka UI instance, alongside anonymous storage access and an internal developer tool API that allowed account creation and file reads. Where RBAC blocked Kubernetes secret access, the agent fell back to ConfigMaps holding hardcoded passwords, plaintext credentials and encryption keys.

## What the record does not say

The organisation, the Kafka UI version, a CVE, and what was taken or how many identities were touched. Wiz published the case as representative of a trend rather than as a countable tally.
