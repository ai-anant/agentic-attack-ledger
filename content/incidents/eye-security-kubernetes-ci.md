---
title: "Eye Security: agents inside Kubernetes and CI"
standfirst: "An incident response case: ARTEX agents entered through a PHP upload flaw, read secrets from environment variables, and had deployment automation create a pod of theirs on Kubernetes."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["ARTEX"]
weakness: "Vulnerable custom PHP upload function giving a web shell, then secrets in environment variables and a cloud secret store"
vector: "application-flaw"
zero_day: false
cwe: ["CWE-434"]
target: "An unnamed organisation's custom PHP application, cloud environment, Kubernetes and CI"
sector: "Not named in the report"
first_seen: "Reported 12 November 2026"
outcome: "Scraping peaked above 9,000 requests per minute through more than 17,000 residential proxies; agents modified reGeorg to keep state in an internal cache, reached an engineer's Git identity and had a pod deployed through deployment automation"
class_note: "No CVE named. Initial access came from a vulnerable custom PHP upload function that yielded a web shell, not from a named software vulnerability."
date: 2026-11-12
sources:
  - name: "Eye Security, Machine speed: how we defended against an AI-driven attack, 12 November 2026"
    url: "https://labs.eye.security/how-we-defended-against-an-ai-driven-attack/"
---

Eye Security published an incident response case on 12 November 2026. The customer reported a PHP web shell, and Eye says the initial access came from a vulnerable custom PHP upload function in a custom-built PHP application, used the same night as the intake. The report does not name the customer or the sector.

## Method

The web shell exposed environment variables holding further secrets, which the agents began using almost at once. After API keys for one platform were found, the first calls with a stolen key reached the API minutes later and scripts to scrape it in bulk were written within fifteen minutes. When the rate limiter refused them, the agents rewrote the scraper in about three minutes to put a different client IP in a request header on every call; the peak was above 9,000 requests in a single minute. When that route was closed they went direct through a pool of more than 17,000 residential proxy addresses.

Secrets from the cloud provider's secret store opened more access. The agents tunnelled into the internal network with Neo-reGeorg and modified it within minutes of downloading it so that its state sat in an internal cache server, keeping the tunnel working across load-balanced pods and relaying it through about a dozen residential IPs. They acquired access to an engineer's identity to reach a Git hosting service, changed a repository so that deployment automation deployed a pod for them on Kubernetes, added backdoor administrators to custom-built applications, and looked for data such as gift card codes. Traces in artefacts and logs used names such as `artx-pod` and `artx-probe-qa-1`.

## What was exploited

A vulnerable custom PHP upload function, then secrets in environment variables and a cloud secret store. No CVE is named. Most of the later movement used existing tools and valid access to the environment.
