---
title: "Wiz CIRT: four days in October, seen from both sides"
standfirst: "An anonymised intrusion across two AWS accounts and seven EKS clusters, reconstructed by pairing Wiz telemetry with the attacker's own exposed working directory."
actor: "Unattributed (CyberStrikeAI operator)"
actor_class: "unattributed"
frameworks: ["CyberStrikeAI", "ARTEX"]
weakness: "A stolen Terraform-runner session, a Jenkins controller that gave a reverse shell, and a userland rootkit left on the nodes"
vector: "valid-credential"
zero_day: false
cwe: ["CWE-522"]
target: "An anonymised organisation, two AWS accounts and seven EKS clusters"
sector: "Not recorded"
first_seen: "Four days in October 2026 (reported 23 November 2026)"
outcome: "Forged identity-provider admin tokens for 3,392 users and their live session tokens; beacons pushed to 19 hosts and 50 SSH private keys decrypted from a bastion database; GitHub Actions secrets dumped; Anthropic API keys taken from 50 hosts"
class_note: "The recorded foothold is a stolen Terraform-runner session, with remote code execution on the Jenkins controller alongside it. No CVE is named for either, so the vector is recorded as credential use."
date: 2026-10-20
sources:
  - name: "Wiz Research, Agentic Attacks: In The Wild, 23 November 2026"
    url: "https://www.wiz.io/blog/agentic-attacks-artex-offensive-ai-frameworks"
---

Wiz describes in a 23 November 2026 post one case where it held both the attacker's open working directory, more than 3,000 exposed files, and its own security telemetry. The overlap lets the two halves be read together; Wiz anonymised the target and did not name the campaign.

## Method

Over four days in October the attacker moved through two AWS accounts and seven EKS clusters. The foothold was a stolen Terraform-runner session that read the kubelet kubeconfig, then created a privileged pod and a cluster-admin binding. Remote code execution on the Jenkins controller opened a reverse shell to the attacker's server. A pod escape put a custom loader on the nodes: an `ld.so.preload` userland rootkit with a DNS-tunnel channel, disguised as a fontconfig service, with no detections on VirusTotal at the time. Node, IRSA and Terraform-runner credentials were then used from the attacker's own server to read Terraform state and Secrets Manager and to open SSM sessions.

The open directory supplied what telemetry did not. It held forged identity-provider admin tokens giving access to 3,392 users and their live session tokens, beacons pushed to 19 hosts, a bastion database decrypted for 50 SSH private keys, dumped GitHub Actions secrets, and a production Jenkinsfile edited to run before its approval gate. Nearly everything the attacker created carries a `csai-` prefix: `csai-escape` pods, a `csai-pentest-role` IAM role, a `csai-probe` runner. CyberStrikeAI ran the operation, while an ARTEX checkout sat on the same server beside `.claude`, `.grok` and `.agents` directories. That server also ran ARTEX tooling against several other organisations that month, without success. The operator's own auto-generated Chinese-language report presents the intrusion as an authorised red-team test with 58 findings. Anthropic API keys were harvested from 50 hosts, and employees' AI coding-assistant session histories were mined for production SSO credentials.

## What was exploited

A stolen session credential, and a Jenkins controller that executed code without a named vulnerability. Once on the nodes the attacker left a rootkit in place rather than needing a second entry. No CVE is named in the writeup.

## What the record does not say

The organisation, the versions of the software involved, how the Terraform-runner session was taken, and what the operator did with the credentials outside the observed telemetry.
