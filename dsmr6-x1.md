# DSMR6 and the X1 customer interface <!-- omit in toc -->

Public information about the next generation of Dutch smart meters (DSMR6, programme name *NextGen*) and its X1 customer interface, which replaces the P1 port. Status: **16-12-2026**. All claims link to a source listed in [sources.csv](sources.csv); where no public source exists, we say so.

## Contents <!-- omit in toc -->
- [Summary](#summary)
- [ICT specifications of the gateway: what is known and what is not](#ict-specifications-of-the-gateway-what-is-known-and-what-is-not)
- [X1 interface: technical specification (werkversie 6.0.0)](#x1-interface-technical-specification-werkversie-600)
- [Architecture and suppliers](#architecture-and-suppliers)
- [Timeline](#timeline)
- [Open items in the X1 Companion Standard](#open-items-in-the-x1-companion-standard)
- [Sources](#sources)

## Summary

* **Standard.** The only published document is the [X1 Companion Standard 6.0.0](https://www.netbeheernederland.nl/sites/default/files/2025-12/dsmr_6.0.0_x1_companion_standard.pdf), a *werkversie* dated 17-12-2025 [[nbnl-dsmr-6.0.0-x1](#sources)]. On 16-12-2026 the PDF was still served unchanged (same SHA-256 as on 31-10-2026), the [publication page](https://www.netbeheernederland.nl/publicatie/x1-companion-standard) still said *"Dit document is op dit moment niet beschikbaar"*, and no newer version or API specification had been published.
* **Gateway supplier.** Trilliant announced on 20-10-2026 that the DSOs selected it to develop and deliver DSMR6 gateways, after a tender with 25 applicants [[tdworld-trilliant-2026-10-20](#sources)]. Fleet and device management will use Trilliant's *UnitySuite* platform. The DSOs want two suppliers for each hardware component [[kgg-kamervragen-2026-01-14](#sources)]; a second *Gateway + OS* tender was planned "from 2026" [[nextgen-relatiedag-2025-06-19](#sources)].
* **Operating system.** The gateway runs an **OS based on embedded Linux**, with **one shared OS for all gateway types** and a separate app layer [[alliander-dutchpower-2025-04-11](#sources)]. The app layer was awarded to **Schuberg Philis** (Schiphol-Rijk) [[tenderned-dsmr6-app-layer-award](#sources)].
* **First installations.** The planned go-live is 1-7-2027 (milestone MS4) [[nextgen-relatiedag-2025-06-19](#sources)]. DSOs will keep installing SMR5 meters until their stock runs out, which they expect in autumn 2027 [[kgg-kamervragen-2026-02-03](#sources)].
* **Not public:** processor, memory, flash storage, secure element, cryptographic algorithms and whether post-quantum cryptography (PQC) is supported. See the next section.

## ICT specifications of the gateway: what is known and what is not

The X1 Companion Standard says explicitly that it is *not* a full interface specification and that *"de hardware-specificaties en -standaarden van de interface worden dan ook niet uitvoerig in dit document beschreven"* (§1.2.2). The table below separates what is stated in a source (✅), what is stated only in a presentation or press release (🟡), and what we could not find in any public source (❌).

| Topic | Status | What is known | Source |
| :---- | :----: | :------------ | :----- |
| Operating system | 🟡 | *"Operating System gebaseerd op embedded Linux, deze versie is gericht op de kenmerken van kleinere elektronica apparaten"*; *"Eén gedeeld Operating System voor alle type gateways"*; OS and app layer are separated. Distribution (e.g. Yocto, OpenWrt) and kernel version: not public. | [alliander-dutchpower-2025-04-11](#sources) |
| OS procurement | ✅ | Gateway hardware and OS were procured together: tender *DSMR6 Gateway and OS* (innovation partnership, published 03-05-2024, 8 years, estimated €732.6 million excl. VAT, at most 8 candidates in the second stage, GPA applies). | [ted-265518-2024](#sources) |
| App layer | ✅ | Separate software layer (the *applicatielaag*) for the "smart" functions, X1 portal, logs and firmware updates; awarded to Schuberg Philis (contract 01-05-2025 until 29-04-2034, €16 million, framework maximum €32 million). Third parties cannot install apps on the gateway. | [nbnl-dsmr-6.0.0-x1](#sources) §2.3, §3.1.3; [tenderned-dsmr6-app-layer-award](#sources) |
| Processor (CPU/SoC) | ❌ | Not public. | |
| RAM / flash storage | ❌ | Not public. A lower bound follows from the data that must be kept (see [retention](#x1-interface-technical-specification-werkversie-600)): up to 60 months of daily and monthly values plus 15-minute values for 7 days, for E and G. | |
| Secure element / TPM / HSM | ❌ | Not public. | |
| PKI | ✅ | Separate tender *DSMR6 Public Key Infrastructure (PKI)*, published in Q4 2024. Awarded to an unnamed Dutch party; the government says confidential security measures apply. The X1 TLS certificate is issued by an internal PKI; the public root CA certificate will be published later. | [nextgen-relatiedag-2025-06-19](#sources); [kgg-kamervragen-2026-02-03](#sources); [nbnl-dsmr-6.0.0-x1](#sources) §10 |
| TLS | ✅ | TLS, *minimaal v1.3*, on all X1 traffic (REST and WebSocket, `wss://`). Cipher suites, key types and curves are not specified. | [nbnl-dsmr-6.0.0-x1](#sources) §4.1.4 |
| Signed meter readings | ✅ | 15-minute E values and hourly G values are cryptographically signed and can be checked against public certificates from the DSOs. Algorithm and format follow later. | [nbnl-dsmr-6.0.0-x1](#sources) §6.2.5–6.2.6 |
| Post-quantum cryptography | ❌ | **No public source mentions PQC** (for example ML-KEM or ML-DSA) for DSMR6. TLS 1.3 *allows* hybrid post-quantum key exchange, but the standard neither requires nor mentions it. | |
| Head-end / back end | ✅ | The DSOs build the central head-end system themselves, *"en maken daarbij geen gebruik van buitenlandse fabrikanten"*; data is secured by encryption. | [kgg-kamervragen-2026-01-14](#sources) |
| Firmware updates | 🟡 | Remote updates of the app layer and OS across all gateways (*"updates en nieuwe applicaties gemakkelijk over alle assets worden uitgerold"*). Update mechanism (A/B, signing): not public. X1 may be briefly unavailable during an update. | [nextgen-relatiedag-2025-06-19](#sources); [nbnl-dsmr-6.0.0-x1](#sources) §12.2 |
| WAN communication (X4) | 🟡 | The gateway contains the (mobile) communication module to the DSO. Trilliant mentions a *"hybrid communications architecture"*; which radio technologies (LTE-M, NB-IoT, 450 MHz, …) is not public. | [nbnl-dsmr-6.0.0-x1](#sources) §3.1.3; [tdworld-trilliant-2026-10-20](#sources) |
| Meter links (X2/X3) | ❌ | X2 (gas meter–gateway) and X3 (E meter–gateway) exist; their specifications are not public. | [nbnl-dsmr-6.0.0-x1](#sources) §3.1.4 |
| Supply-chain requirement | ✅ | Assembly and production of critical gateway parts must take place in a GPA country. | [kgg-kamervragen-2026-02-03](#sources) |
| Lifetime | 🟡 | Base E meter: more than 25 years; the gateway is meant to be replaced in between (earlier interview: communication module about 15 years, metrology module about 30 years). Trilliant mentions a "20-year plus investment". | [nextgen-relatiedag-2025-06-19](#sources); [nbnl-uitnetnl42-2024](#sources); [tdworld-trilliant-2026-10-20](#sources) |
| Display and buttons | ✅ | The gateway has no buttons or display; it uses those of the E meter (or of the gas meter in a gas-only setup). | [nbnl-dsmr-6.0.0-x1](#sources) §3.1.3, §13.1 |

## X1 interface: technical specification (werkversie 6.0.0)

Source for this section: [nbnl-dsmr-6.0.0-x1](#sources). Machine-readable values are also in the X1 row of [dsmr-p1-specs.csv](dsmr-p1-specs.csv).

### Physical layer and network <!-- omit in toc -->

| Item | Value | § |
| :--- | :---- | :- |
| Connector | RJ45 (ANSI/TIA 1096-A / ISO 8877), Cat5 or better, shielded or unshielded | 4.1.2 |
| Ethernet | *minimaal 100Base-T* in the text; table 1 lists 1000BASE-T (IEEE 802.3ab) | 4.1.1–4.1.2 |
| PoE | none | 4.1.2 |
| Wi-Fi | none: wired only, on purpose (*"geen stekker in de X1 poort betekent geen data ontsluiting"*) | 4.2.1 |
| USB-C | power only, max. 500 mA at 5 V (2.5 W), short-circuit proof, powered from the customer's metered circuit; no data | 4.1.3 |
| Protocols | Ethernet, MAC, LLDP; IPv4, IPv6, ICMP, ARP, DHCP; TCP; TLS ≥ 1.3; HTTP, DNS, mDNS, JSON | 4.1.1, 4.1.4 |
| Addressing | DHCP client; fallback APIPA 169.254.0.1–169.254.254.255 / 255.255.0.0 | 4.3.1–4.3.2 |
| Discovery | mDNS host name `X1-interface.local` (then `X1-interface-1.local`, …), service `DSMR-X1-Interface`; IP address and host name shown on the E meter display | 4.3.3–4.3.4 |
| Topology | router with a DHCP server, or one device connected directly; a switch without a DHCP server and several devices is *not supported*; existing P1 devices via an X1-P1 converter | 4.2.3 |
| Internet | not needed and not used; local access only | 4.2.2 |

### Access control <!-- omit in toc -->

* A device requests an **API token** with a friendly name, a UUID and the data profiles it wants. The customer approves on the **meter (buttons and display)** or in the **local customer portal** (`https://X1-interface.local`). A request is valid for 10 minutes (§5.1).
* Tokens are valid for **90 days** and are renewed each time they are used; the customer can revoke them at any time (§5.2). Admin functions in the portal need a confirmation on the meter and stay open for 60 minutes (§9.2.2).
* Data profiles (§5.3): `P1`, `E-REALTIME`, `E-HISTORIC`, `E-BILLING`, `PQ-REALTIME`, `PQ-HISTORIC`, `G-REALTIME`, `G-HISTORIC`, `G-BILLING`.
* Because the portal certificate comes from an internal CA, browsers will show a certificate warning; alternatives "are being explored" (§10.2).
* The customer can block history (for example when moving house; this cannot be undone) and can ask the DSO to switch X1 off remotely (§12).

### API and timing <!-- omit in toc -->

| Endpoint (draft, *"niet definitief"*) | Type | Use |
| :------------------------------------ | :--- | :-- |
| `GET /api/meters`, `GET /api/meters/{equipmentId}`, `GET /api/meters/{equipmentId}/measurements` | REST (JSON), synchronous, rate-limited | historical data, one resolution per request |
| `wss://x1-interface.local/api/realtime` | WebSocket (JSON) | chosen OBIS objects, **at most 1 message per second** |
| `wss://x1-interface.local/api/legacy-p1` | WebSocket | P1 telegram following DSMR 5.0.2 P1 |

Gas values on X1 are *"tot 5 minuten oud"* (§5.3). The DSO itself reads meters at most once a day, usually at night, and may read 15-minute values for imbalance settlement [[kgg-kamervragen-2026-01-14](#sources)].

### Historical data kept in the gateway (§7.3, table 8) <!-- omit in toc -->

| Meter | Resolution | Retention | Max. values |
| :---- | :--------- | :-------- | ----------: |
| Electricity | 15 minutes | 7 days | 672 |
| Electricity | 1 hour | 30 days | 720 |
| Electricity | 1 day | 24 months | 730 |
| Electricity | 1 month | 60 months | 60 |
| Gas | 5 minutes | 1 hour | 12 |
| Gas | 1 hour | 30 days | 720 |
| Gas | 1 day | 24 months | 730 |
| Gas | 1 month | 60 months | 60 |

The PDF's text layer shows this table out of alignment; the rows above are our reading of it.

## Architecture and suppliers

The DSMR6 *meetinrichting* consists of five separately procured components [[kgg-kamervragen-2026-02-03](#sources)]:

| Component | Tender | Supplier(s) | Source |
| :-------- | :----- | :---------- | :----- |
| E meter (base metering module, no switch, no telecom) | *DSMR6 E-meter*; award notice 11-12-2025; 7,933,740 units, €592,517,432; 8 years + 3×2 years | Kaifa Technology Netherlands B.V. (60 %) and Sagemcom Energy & Telecom SAS (40 %) | [kgg-kamervragen-2026-02-03](#sources); [nbnl-toelichting-aanbesteding-2026-01-02](#sources) |
| Gateway + OS | *DSMR6 Gateway and OS* (TED 265518-2024) | Trilliant (announced 20-10-2026); second tender planned from 2026 | [ted-265518-2024](#sources); [tdworld-trilliant-2026-10-20](#sources); [nextgen-relatiedag-2025-06-19](#sources) |
| App layer (software) | *DSMR6 App-layer* (TN-537823) | Schuberg Philis B.V. | [tenderned-dsmr6-app-layer-award](#sources) |
| Gas meter | *DSMR6 G-meter* (Enexis, 2025; lot 1 G4/G6, lot 2 G10/G16/G25; estimated €475 million) | "two European suppliers" (names not found) | [openprocurements-dsmr6-g-meter](#sources); [kgg-kamervragen-2026-02-03](#sources) |
| PKI | *DSMR6 Public Key Infrastructure (PKI)* (Q4 2024) | a Dutch party (name not public) | [kgg-kamervragen-2026-02-03](#sources) |

Interfaces: **X1** customer (on the gateway), **X2** gas meter–gateway, **X3** E meter–gateway, **X4** gateway–DSO head-end (mobile) [[nbnl-dsmr-6.0.0-x1](#sources) §3.1.4].

## Timeline

| Date | Event | Source |
| :--- | :---- | :----- |
| 2020–2023 | NextGen research, modularity chosen, product strategy, market consultations | [nextgen-relatiedag-2025-06-19](#sources) |
| 03-05-2024 | Tender *DSMR6 Gateway and OS* published (deadline 03-07-2024) | [ted-265518-2024](#sources) |
| Q4 2024 | Tender *DSMR6 PKI* published | [nextgen-relatiedag-2025-06-19](#sources) |
| 05-03-2025 | App layer: winner chosen (contract signed 01-05-2025) | [tenderned-dsmr6-app-layer-award](#sources) |
| 19-06-2025 | NextGen presentation at the *Relatiedag Marktpartijen*; roadmap Q3 2025 webinar, Q4 2025 Companion Standard and API & test environment, 2026 quarterly updates | [nextgen-relatiedag-2025-06-19](#sources) |
| 01-10-2025 | MS0: suppliers on board | [nextgen-relatiedag-2025-06-19](#sources) |
| 11-12-2025 | Award notice *DSMR6 E-meter* | [kgg-kamervragen-2026-02-03](#sources) |
| 17-12-2025 | X1 Companion Standard 6.0.0 (werkversie) | [nbnl-dsmr-6.0.0-x1](#sources) |
| 01-01-2026 | MS1: initial prototype | [nextgen-relatiedag-2025-06-19](#sources) |
| 01-09-2026 | MS2: production-ready prototype | [nextgen-relatiedag-2025-06-19](#sources) |
| 25-09-2026 | Stedin first DSO on the *MeetComponenten Register* (which will record the gateway from Q2 2027) | [edsn-mcr-stedin](#sources) |
| 20-10-2026 | Trilliant announces it has been selected as gateway supplier | [tdworld-trilliant-2026-10-20](#sources) |
| 01-01-2027 | MS3: scale-up and field tests | [nextgen-relatiedag-2025-06-19](#sources) |
| 01-07-2027 | MS4: go-live | [nextgen-relatiedag-2025-06-19](#sources) |
| autumn 2027 | expected end of SMR5 stock | [kgg-kamervragen-2026-02-03](#sources) |

The roadmap promised an API description and test environment in Q4 2025 and quarterly updates in 2026; on 16-12-2026 we found neither in public.

## Open items in the X1 Companion Standard

The werkversie defers these to a later version:

* the API specification (endpoints, parameters, JSON schemas) (§1.2.2, §8);
* the format of the token request and the login request (§5.1.2, §5.1.3);
* measures against repeated rejected requests (§5.1.7);
* the format of signed 15-minute and hourly values, i.e. the signature algorithm (§6.2.5, §6.2.6);
* the rate limits on historical data (§7.3);
* where the public root CA certificate will be published (§10.1), and how to avoid browser certificate warnings (§10.2);
* the button interaction on a gas meter in a gas-only setup (§13.1).

## Sources

Entries in [sources.csv](sources.csv), by id:

* `nbnl-dsmr-6.0.0-x1`: Netbeheer Nederland, [X1 Companion Standard 6.0.0](https://www.netbeheernederland.nl/sites/default/files/2025-12/dsmr_6.0.0_x1_companion_standard.pdf), 17-12-2025.
* `nextgen-relatiedag-2025-06-19`: K. Woerdeman and A. Bregman, [NextGen: Samen slim meten](https://relatiedagmarktpartijen.edsn.nl/wp-content/uploads/2025/06/NextGen-samen-slim-meten_Relatiedag-Marktpartijen.pdf), Relatiedag Marktpartijen, 19-06-2025 (slides 10, 11, 20, 22, 23). The deck carries a confidentiality notice by Netbeheer Nederland; we only link to it and cite facts.
* `alliander-dutchpower-2025-04-11`: P. Bierman (Alliander), [NextGen – samen naar een flexibele toekomst](https://www.dutchpower.net/wp-content/uploads/2025/04/Paul-Bierman-Alliander.pdf), Dutch Power, 11-04-2025.
* `ted-265518-2024`: TED, [DSMR6 Gateway and OS](https://ted.europa.eu/en/notice/265518-2024/pdf), 03-05-2024.
* `tenderned-dsmr6-app-layer-award`: TenderNed, [DSMR6 App-layer, award notice TN-537823](https://www.tenderned.nl/papi/tenderned-rs-tns/v2/publicaties/386571/pdf), 18-07-2025.
* `tdworld-trilliant-2026-10-20`: T&D World, [Netherlands Advances Next-Generation Smart Metering Infrastructure](https://www.tdworld.com/smart-utility/metering/news/55413183/netherlands-advances-next-generation-smart-metering-infrastructure), 20-10-2026; see also the [Trilliant press release](https://trilliant.com/press-releases/trilliant-selected-by-dutch-dsos-to-help-shape-the-next-generation-of-smart-metering-in-the-netherlands/).
* `kgg-kamervragen-2026-01-14`: Minister of KGG, [answers to questions by Boswijk et al.](https://open.overheid.nl/documenten/fb46c4d3-770e-4bf7-aa7f-1247f0826011/file), 14-01-2026.
* `kgg-kamervragen-2026-02-03`: Minister of KGG, [answers to questions by Van den Berg](https://open.overheid.nl/documenten/1bd6ab7c-148c-4e50-b5a9-308bf9e86a5b/file), 03-02-2026 (also [Aanhangsel Handelingen 2025–2026, nr. 1027](https://www.tweedekamer.nl/downloads/document?id=2026D05157)).
* `nbnl-toelichting-aanbesteding-2026-01-02`: Netbeheer Nederland, [Toelichting op de aanbesteding vernieuwde slimme meter](https://www.netbeheernederland.nl/artikelen/zo-werkt-het/toelichting-op-de-aanbesteding-vernieuwde-slimme-meter), 02-01-2026.
* `nbnl-uitnetnl42-2024`: Netbeheer Nederland, [Uit Net NL #42: de vernieuwde slimme meter](https://www.netbeheernederland.nl/artikelen/uit-net-nl/uit-net-nl42-de-vernieuwde-slimme-meter-vernuft-voor-mens-techniek-en-proces), 02-04-2024.
* `openprocurements-dsmr6-g-meter`: OpenProcurements, [DSMR6 G-meter](https://nl.openprocurements.com/tender/2025-dsmr6-g-meter/) (OJ S 2025/S 014-041296), 17-01-2025.
* `edsn-mcr-stedin`: EDSN, [Stedin als eerste netbeheerder live met het MeetComponenten Register](https://www.edsn.nl/nieuws/stedin-als-eerste-netbeheerder-live-met-het-meetcomponenten-register/), 2026.

Help is welcome: if you have public information on the gateway's processor, memory, secure element, cryptography or the second gateway supplier, please open an issue or a pull request with a link to the source.
