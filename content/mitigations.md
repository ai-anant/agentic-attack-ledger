---
title: "Mitigations"
description: "What the ledger's evidence implies for defender priorities, tied to the Attack Surface Reduction Manifesto and to cases where it was done."
---

Most entries that describe an entry vector did not need a new CVE, an exploit chain or an AI detector. They used a secret that was already public, a credential that was valid, an internet-facing server that did not have to be there, or an update channel someone else could write to.

## What to do

### Take consoles and services off the internet

> "Default deny belongs everywhere: ports, API endpoints, service access, egress. If it is not needed and documented, block it."

[Expose Nothing by Default](https://reducetheattacksurface.com/manifesto/infrastructure-asr/expose-nothing-by-default/) · Evidence in the ledger: [Unit 42]({{< relref "/incidents/unit42-european-government-entity" >}}), [December Microsoft]({{< relref "/incidents/microsoft-aspnet-iis-cves" >}}), and ThreatDefence's count of more than seven thousand internet-facing agent consoles, 3,273 of them ARTEX or AntiFox.

Where it is done:

- [CISA ordered agencies to take management interfaces off the internet](https://reducetheattacksurface.com/case-studies/cisa-bod-23-02-management-interfaces/)
- [A presidential memorandum gave federal agencies 90 days to remove internet exposure that is not operationally necessary](https://reducetheattacksurface.com/case-studies/nspm-19-remove-internet-exposure/)
- [Okta removed the Apache service that handled SSL at its edge and terminated several hundred servers](https://reducetheattacksurface.com/case-studies/okta-apache-edge-removal/)

More: [decommissioning case studies](https://reducetheattacksurface.com/tags/decommissioning/)

### Get secrets out of public places and rotate what leaked

> "Passwords, API keys, tokens and certificates need a lifecycle: created on purpose, rotated on a schedule, scoped to one job, deleted when the job ends."

[Secret Lifecycle ASR](https://reducetheattacksurface.com/manifesto/iam-asr/secret-lifecycle-asr/) · Evidence in the ledger: [GitHub secrets]({{< relref "/incidents/github-secrets-to-keyvault" >}}), [AntiFox web.config]({{< relref "/incidents/arctic-wolf-antifox-iis" >}}).

Where it is done:

- [Google Cloud made service account keys opt-in for new organizations](https://reducetheattacksurface.com/case-studies/google-cloud-sa-key-defaults/)
- [Azure DevOps shipped a policy to block PAT creation, and global PATs stop working on 27 January 2027](https://reducetheattacksurface.com/case-studies/azure-devops-pat-creation-blocked/)
- [Mastra removed an npm token bypass after one stolen account published 116 packages](https://reducetheattacksurface.com/case-studies/mastra-npm-token-bypass/)

More: [secrets case studies](https://reducetheattacksurface.com/tags/secrets/)

### Shrink credential reach and lifetime

> "Static access keys never expire, get copy-pasted into several places, are hard to rotate without breaking things, and end up in git."

[Service Identity Discipline](https://reducetheattacksurface.com/manifesto/iam-asr/service-identity-discipline/#prefer-short-lived-credentials-over-static-keys) · Evidence in the ledger: [ConnectWise]({{< relref "/incidents/storm-0940-connectwise-oauth" >}}), [Ivanti ITSM]({{< relref "/incidents/storm-3429-ivanti-itsm" >}}), [canary keys]({{< relref "/incidents/dragos-canary-aws-keys" >}}).

Where it is done:

- [Sendbird deleted every IAM user its engineers logged in with, and stopped granting the breakglass role by default](https://reducetheattacksurface.com/case-studies/sendbird-human-iam-users-deleted/)
- [Eukarya deleted SaaS access when the PAM grant expired instead of downgrading it](https://reducetheattacksurface.com/case-studies/eukarya-tempura-standing-access/)
- [Microsoft decommissioned 1.4 million unused Entra applications](https://reducetheattacksurface.com/case-studies/microsoft-entra-azure-service-manager/)

More: [least-privilege case studies](https://reducetheattacksurface.com/tags/least-privilege/)

### Control the update path

> "An external dependency is fast to add; you do not control updates, patches, or the maintainer."

[Internal Reuse Over External Dependence](https://reducetheattacksurface.com/manifesto/software-asr/internal-reuse-over-external-dependence/#prefer-internal-libraries-you-can-control) · Controls for install hooks, lockfiles and signed binaries are under [Build Tools and Install Scripts](https://reducetheattacksurface.com/manifesto/software-asr/third-party-code-and-tooling-integration-deep-dive/#build-tools-and-install-scripts). Evidence in the ledger: [DEUTZ SerDia updater]({{< relref "/incidents/deutz-serdia-supply-chain" >}}).

Where it is done:

- [Chromium requires steering council and security approval to add a third-party library](https://reducetheattacksurface.com/case-studies/chromium-third-party-gate/)
- [Kyverno removed 13 Alibaba Cloud modules it never imported, and go.mod lost 71 entries](https://reducetheattacksurface.com/case-studies/kyverno-removed-flagged-modules/)
- [WitFoo forked all 450 external packages, then cut the vendored tree by 40%](https://reducetheattacksurface.com/case-studies/witfoo-dependency-fork/)

More: [supply-chain case studies](https://reducetheattacksurface.com/tags/supply-chain/)

### Patch internet-facing software quickly, and check for persistence

> "Patching alone will not always suffice. Organisations will need to replace technologies, or bring them back within support."

NCSC, quoted in [The Subtraction Mindset](https://reducetheattacksurface.com/manifesto/methodology/#1-the-subtraction-mindset) · Evidence in the ledger: [December ASP.NET and IIS CVEs]({{< relref "/incidents/microsoft-aspnet-iis-cves" >}}).

Where it is done:

- [Freelock turned off every site it hosted for nine hours rather than serve PHP it could not patch](https://reducetheattacksurface.com/case-studies/freelock-php2shell-shutdown/)
- [Microsoft Digital deletes a vulnerable app from every managed device instead of waiting for a patch](https://reducetheattacksurface.com/case-studies/microsoft-digital-tech-evict/)
- [PrintNightmare's official fix was to turn the print spooler off](https://reducetheattacksurface.com/case-studies/printnightmare-spooler/)

More: [patching case studies](https://reducetheattacksurface.com/tags/patching/)
