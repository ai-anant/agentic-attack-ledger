---
title: "Datadog: ARTEX in AWS environments"
standfirst: "Datadog observed ARTEX in several AWS environments in October 2026, using compromised long-term IAM keys and anonymous sign-ups on public Cognito user pools."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["ARTEX"]
weakness: "Compromised long-term IAM access keys and unauthenticated public Cognito user pools"
vector: "valid-credential"
zero_day: false
cwe: ["CWE-522"]
target: "AWS environments; financial data as the stated focus"
sector: "Financial services"
first_seen: "October 2026"
outcome: "CloudWatch log searches for financial information and secrets; hundreds of internet-exposed ARTEX consoles found"
class_note: "No CVE. Long-lived access keys and anonymous sign-ups on public Cognito pools were the two starting points observed."
date: 2026-11-09
sources:
  - name: "Datadog Security Labs, On the hunt for ARTEX: understanding agentic attacks in AWS environments, 9 November 2026"
    url: "https://securitylabs.datadoghq.com/articles/artex-agentic-attacks-aws-environments/"
---

Datadog Security Labs reported on 9 November 2026 that it observed ARTEX activity against several AWS environments in October 2026, with a focus on financial data. The two initial access vectors it saw were compromised long-term AWS access keys and public Amazon Cognito user pools.

## Method

With compromised IAM keys the agents searched CloudWatch logs with FilterLogEvents for financial information, file paths and secrets including long-lived AKIA access keys and passwords. Against Cognito pools the activity was unauthenticated: anonymous sign-ups, token collection and account enumeration. Datadog also described the console internals, including the blackboard graph of tasks and findings and a placeholder file request before each guessing burst, and found hundreds of internet-exposed ARTEX consoles, often in Mandarin and hosted in Singapore and Hong Kong.

## What was exploited

Long-lived IAM access keys that were already leaked, and public Cognito pools that allowed anonymous sign-up. No software vulnerability is named.

## What the record does not say

Which organisations were affected and how much data was accessed.
