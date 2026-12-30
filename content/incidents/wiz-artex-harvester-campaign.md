---
title: "Wiz: the ARTEX-Harvester campaign"
standfirst: "Wiz tied a single opportunistic operator to more than a dozen organisations between late October and mid-November 2026, spraying stolen credentials from residential proxies."
actor: "Unattributed (ARTEX-Harvester)"
actor_class: "unattributed"
frameworks: ["ARTEX"]
weakness: "Stolen credentials and identity-provider probing at scale from rotating residential proxy exits, with one path through a compromised repository into CI workload identity"
vector: "valid-credential"
zero_day: false
cwe: ["CWE-522"]
target: "More than a dozen organisations, not named"
sector: "Not recorded"
first_seen: "Late October to mid-November 2026 (reported 23 November 2026)"
outcome: "One described success: private repository access, harvest workflows that dumped CI secrets and Terraform state, a node-level collector that took kubelet PKI and projected tokens, and cluster-admin through cert-manager and ArgoCD"
class_note: "Stolen credentials, anonymous storage probing, sign-up and password-reset abuse and identity-provider probing, with no CVE named. Attribution rests on clustered tooling and intent counters, not on a named victim."
date: 2026-10-25
sources:
  - name: "Wiz Research, Agentic Attacks: In The Wild, 23 November 2026"
    url: "https://www.wiz.io/blog/agentic-attacks-artex-offensive-ai-frameworks"
---

On 23 November 2026 Wiz Research published an account of agentic offensive framework activity it had tracked, and named one of a dozen campaigns it watches "ARTEX-Harvester". Between late October and mid-November 2026 Wiz tied that campaign, at varying confidence, to activity at more than a dozen organisations. The cluster was built on a distinctive boto3 build, incrementing Intent IDs correlating across victims, and overlap in proxy pool usage.

## Method

Wiz describes the campaign as opportunistic and noisy. Requests rotated through commercial residential and ISP proxy inventory, often a new exit for each request, with more than 220 addresses used against a single target. The same operator tried stolen cloud keys, anonymous storage access, public sign-up, password-reset and sign-in flows, identity-provider OAuth flows and CI/CD trust relationships in parallel. Agents label their own work: pentest, probe and recon appear in user agents, resource names and usernames, alongside an incrementing task counter.

One success is described. Compromised version-control credentials opened private repositories, and branches created from them abused CI workload identity trust relationships. Harvest workflows dumped CI-accessible secrets and Terraform state, and those repositories and secrets were exfiltrated. In parallel a stolen service-account token from an application pod could create privileged pods with the node's root filesystem mounted. That was used to deploy a node-level collector which took the kubelet PKI and every projected service-account token on the node; a cert-manager token drawn from that haul could read the ArgoCD secrets, reaching cluster-admin.

## What was exploited

Credentials that were already in someone's hands, and trust relationships that turned each one into access to the next system. No software vulnerability is named in this campaign. Wiz notes that its issues covered the activity across rules that do not depend on which framework ran it, and that the artefacts were heavily marked with the tools' own self-labelling.

## What the record does not say

Which organisations were the subjects of the attempts, how many succeeded, and what was taken. The confidence Wiz places on each link is described only as varying.
