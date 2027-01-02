---
title: "Lithuania's e-government gateway breached, 2.9 million accounts exposed"
standfirst: "VSSA says attackers reached the E-Government Gateway through the Geological Survey's connection channels and took data on 2.9 million accounts, with AI tools suspected."
actor: "Unattributed"
actor_class: "unattributed"
frameworks: ["Unspecified AOF"]
weakness: "Unnamed weakness in an internal component of the gateway, reached through the Geological Survey's normal connection channels under a data-exchange agreement"
vector: "software-vulnerability-unnamed"
zero_day: false
cwe: []
target: "Lithuania's State Information Resources Interoperability Platform (VIISP, the E-Government Gateway) and its users, plus the Migration Information System (MIGRIS)"
sector: "Government"
first_seen: "31 December 2026"
outcome: "Data on 2.9 million accounts taken (2.7 million individuals and 200,000 legal entities), including personal codes, about 200,000 bank account numbers and several tens of thousands of addresses; NKSC alert raised to its highest level"
class_note: "Officials describe access through a trusted partner channel and an unnamed weakness in an internal component; no CVE and no named framework appears in the statements."
date: 2027-01-01
sources:
  - name: "LRT.lt, Per 30 min. ataką pavogė 2,9 mln. naudotojų duomenų: paaiškino, ko nedaryti gyventojams (VSSA statement), 1 January 2027"
    url: "https://www.lrt.lt/naujienos/mokslas-ir-it/11/3162109/per-30-min-ataka-pavoge-2-9-mln-naudotoju-duomenu-paaiskino-ko-nedaryti-gyventojams"
  - name: "LRT.lt, Įsilaužta į „Elektroninius valdžios vartus“: galėjo būti pasiekti gyventojų duomenys, 31 December 2026"
    url: "https://www.lrt.lt/naujienos/mokslas-ir-it/11/3161380/isilauzta-i-elektroninius-valdzios-vartus-galejo-buti-pasiekti-gyventoju-duomenys"
  - name: "LRT.lt (BNS), Dėl kibernetinio incidento sustabdyta Geologijos tarnybos informacinių sistemų veikla, 31 December 2026"
    url: "https://www.lrt.lt/naujienos/mokslas-ir-it/11/3161235/del-kibernetinio-incidento-sustabdyta-geologijos-tarnybos-informaciniu-sistemu-veikla"
  - name: "LRT.lt, Agentūra: įsilaužiant į valstybės duomenų sistemą intensyviai naudotos DI priemonės, 1 January 2027"
    url: "https://www.lrt.lt/naujienos/mokslas-ir-it/11/3162066/agentura-isilauziant-i-valstybes-duomenu-sistema-intensyviai-naudotos-di-priemones"
  - name: "Delfi (ELTA), Nuo sekmadienio galėsite pasitikrinti, ar nutekinti jūsų duomenys: ką reikia žinoti?, 2 January 2027 (archived copy)"
    url: "https://web.archive.org/web/20270102123935/https://www.delfi.lt/naujienos/lietuvoje/griksas-po-kibernetines-atakos-suburta-darbo-grupe-iki-auksciausio-lygio-pakeltas-nksc-budrumas-120355755/"
  - name: "LRT.lt (BNS), Ministras Grikšas: sekmadienį gyventojai galės pasitikrinti, ar jų duomenys buvo pavogti, 2 January 2027"
    url: "https://www.lrt.lt/naujienos/lietuvoje/2/3163033/ministras-griksas-sekmadieni-gyventojai-gales-pasitikrinti-ar-ju-duomenys-buvo-pavogti"
---

On 31 December 2026 the State Digital Solutions Agency (VSSA) recorded an intrusion into the State Information Resources Interoperability Platform (VIISP), better known as the E-Government Gateway, and blocked it. In a statement on 1 January 2027 it said the attackers broke into the network of the Lithuanian Geological Survey and from there connected to VIISP, taking data on 2.9 million platform users, individuals and legal entities. The preliminary finding is that the connection used the Geological Survey's information-system communication channels, the ones the service normally uses to reach the gateway, under data-exchange agreements in force between VSSA and the service.

## Method

VSSA says the attack ran at high speed. Its 1 January statement put the attack at up to 30 minutes, with commands generated and executed at very high speed, and said specialists suspect that automated AI tools were used intensively. A VSSA representative, Justinas Petkus, told LRT radio that automated artificial-intelligence tools and instruments were intensively used during the break-in and that the investigation was continuing. On 2 January the VSSA deputy director, Arminas Rakauskas, said the intrusion itself took about 40 minutes and activity in the system lasted more than ten hours, and that AI tools were used in the attack.

Earlier on 31 December the Centre of Registers said it had suspended the Geological Survey's information systems and restricted its integration access, including user accounts and access keys, after receiving information about a possible threat. It said initial monitoring of the data-exchange interface had shown no signs of suspicious activity.

The Prime Minister, Mindaugas Sinkevičius, wrote on Facebook that the country faces a new type of threat in which attacks are prepared using artificial intelligence and carried out in an instant and at very wide scale, automatically searching for the weakest points in systems. He called a meeting of the National Security Commission for Saturday 2 January. After it, Economy and Innovation Minister Edvinas Grikšas said an IT incident rapid response team of Lithuanian and foreign experts was being formed and would review the whole state IT infrastructure, and the National Cyber Security Centre raised its alert level to the highest, the fourth. Residents could check from 17:00 on Sunday 3 January whether their data was taken and what was taken. Grikšas said he would approach the European Commission and the ministers of the other EU member states, using Lithuania's presidency of the EU Council.

VSSA says the attackers used virtual servers and anonymous servers abroad, that the state where that infrastructure ran has not been established, and that the identity and location of those responsible are unknown.

The Interior Ministry said VIISP sent larger than usual data requests to the Migration Information System web service (MIGRIS). Preliminary data suggests the codes of foreigners with interests in Lithuania (ILTU) and the personal codes of some foreigners may have been reached. Specialists assess that the data of other residents was not reached.

## What was exploited

VSSA's statement names no CVE and no product flaw. On 2 January Rakauskas said the intruders breached the Geological Survey's network and through it reached an internal component of the gateway system, that a vulnerability in that internal component was found with AI tools and used, and that the attack was stopped by disconnecting the Survey's network from the system. He said the internal components at the Geological Survey and at VSSA had until then been treated as trusted, and that zero-trust principles, a review of the connections between systems and servers, and technical measures on internal channels would follow.

The data taken includes names and surnames, dates of birth, personal codes, and the names and codes of legal entities. Where users had stored them in their profiles, bank account numbers, phone numbers and email addresses could also have been reached. On 2 January Rakauskas gave the breakdown as 2.7 million individuals and 200,000 legal entities, about 200,000 bank account numbers and several tens of thousands of addresses. VSSA said the data alone is not enough to log in to online banking or the gateway, and warned of targeted fraud and social-engineering calls that quote real personal data.

## What the record does not say

Which internal component, which weakness and which code or configuration were involved. No framework, operator or state is identified in the official statements; the Prime Minister and VSSA say AI tools were used or suspected without naming one.
