---
title: "Unit 42: ARTEX probed identity providers, then abused exposed APIs"
standfirst: "Unit 42 observed ARTEX attempts against several unnamed targets from 24 September to 27 October 2026, falling back on API surface when identity attacks failed."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["ARTEX"]
weakness: "Open self-registration in a production web application and unauthenticated write endpoints on a development API"
vector: "application-flaw"
zero_day: false
cwe: ["CWE-306"]
target: "Unnamed organisations' production web applications, development APIs and identity providers"
sector: "Not named in the note"
first_seen: "24 September to 27 October 2026"
outcome: "Self-registered accounts read about 50 MB of API data; unauthenticated writes to a development API were accepted and read back; no identity provider compromise observed"
class_note: "No CVE named. Access came from business logic: self-registration was accepted in a production application and write endpoints on a development API did not require authentication."
date: 2026-10-30
sources:
  - name: "Unit 42 timely threat intel, ARTEX Agentic AI Framework Used to Abuse Exposed APIs and Probe Identity Providers, 30 October 2026"
    url: "https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-10-30-activity-using-ARTEX-agentic-AI.txt"
---

Unit 42 published this note on 30 October 2026. It reports intrusion attempts against several organisations that it assesses used ARTEX, or an ARTEX-derived framework, between 24 September and 27 October 2026, ongoing at publication. The note says other vendors have tied ARTEX to several unrelated threat groups, so ARTEX use alone does not identify an actor.

## Method

Unit 42 describes five stages. Broad reconnaissance covered perimeter scanning, thousands of `ffuf` requests from one source, listing of publicly accessible S3 buckets, and more than 700 denied requests against internal applications behind a cloud provider's Identity-Aware Proxy, aimed at a project management system, message-queue admin consoles, Kubernetes-hosted services and storage buckets. Internal hostnames were enumerated across environment naming conventions such as dev, dev2, pt, qa, sit and prd.

Application mapping followed: JavaScript bundles and source maps, public OpenAPI specifications at `/openapi.json`, `/docs` and `/redoc`, and runtime configuration files. Identity provider probing came next, with a login as a randomly generated nonexistent user to baseline the error response, followed one second later by a login as "admin"; OAuth authorize requests with unregistered redirect URIs across many client IDs, rejected with `illegal_redirect_uri_enhanced`; password spray; and probing of password-reset, pre-auth OTP and MFA-profile endpoints. No successful identity provider compromise was observed.

Unit 42 treats the pacing and targeting as evidence of an LLM planner: bursts of 1 to 14 requests at about one per second separated by pauses of 25 to 31 seconds, routes called only from the downloaded OpenAPI document starting two seconds after download, the specification re-downloaded twice while the agent corrected payloads after HTTP 422 responses, a small set of meaningful route variants tried after 36 rejections, a read-back within one or two seconds of every successful write, and a pause with a change of approach after HTTP 403 responses. In one case API exploitation began two minutes after the last failed authorization attempt, which Unit 42 matches to the documented ARTEX habit of falling back to API surface.

## What was exploited

Two application flaws. In a production web application, self-registration succeeded with HTTP 201 within about 40 minutes, and the accounts read user, role, approval, terms, taxonomy and contact data, about 50 MB in total. In a development API's document store, write operations were accepted without authentication: eight `PUT update-documents` and three `PUT batch-update-documents` calls, each followed by a read-back. Unit 42 says three further sources later replayed the same request sequence without success. No CVE is named.

Infrastructure: the primary source, 31.40.205[.]155, returned `WWW-Authenticate: Basic realm="ARTEX"` and ran a Sub2API gateway on TCP port 8080. A second address, 173.254.220[.]78, ran the same gateway and shares a /24 with a third scanning address; Unit 42 assesses that Sub2API likely supplied model access to the framework's planner, on co-location, without observing traffic between the two services. The domains lanmao666[.]com and lanmao666[.]xyz host a related multi-tenant gateway.

## What the record does not say

The number of organisations targeted, the size of the data read relative to each victim's holdings, and whether self-registration or the write endpoints were changed afterwards.
