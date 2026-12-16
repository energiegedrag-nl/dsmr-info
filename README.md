# DSMR info <!-- omit in toc -->

Technical information about smart meters in the Netherlands (in Dutch: [slimme meter](https://nl.wikipedia.org/wiki/Slimme_meter)) adhering to the Dutch Smart Meter Requirements, more than 100 smart meter types adhering to one of 12 DSMR versions. 

## Table of contents  <!-- omit in toc -->
- [General info](#general-info)
- [DSMR versions: standards](#dsmr-versions-standards)
- [DSMR6 and X1](#dsmr6-and-x1)
- [P1 port specifications](#p1-port-specifications)
- [Smart Electricity Meters](#smart-electricity-meters)
- [Sources](#sources)
- [Other related overviews and forums](#other-related-overviews-and-forums)
- [Features](#features)
- [Status](#status)
- [Contributing](#contributing)
- [License](#license)
- [Credits](#credits)

## General info

In this GitHub repository, we collect public information about various smart meters adhering to the Dutch Smart Meter Requirements (DSMR). While working on the research projects [Twomes](https://edu.nl/9fv8w) and [REDUCEDHEATCARB](https://edu.nl/gutuc) and while developing our open hardware [twomes-p1-gateway-hardware](https://github.com/energietransitie/twomes-p1-gateway-hardware) and the open software [twomes-p1-reader-firmware](https://github.com/energietransitie/twomes-p1-reader-firmware), we noticed that information that was needed to create hardware and software designs that would work on as many smart meter in the Netherlands as possible was scattered all over the internet. In this repository, we aim to bring all this information together, mostly in tabular form as .CSV files.

## DSMR versions: standards 

| DSMR version |       Date | Main standard                                                                                                                             | P1                                                                                                                              | P2                                                                                                                              | P3                                                                                                                              | GPRS                                                                                                                              | IP  | Release Notes                                                                                                                      |
| :----------- | ---------: | ----------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- | --- | ---------------------------------------------------------------------------------------------------------------------------------- |
| 2.1          | 04-02-2008 |                                                                                                                                           | [P1](https://github.com/reneklootwijk/node-dsmr/blob/master/docs/P1%20Companion%20Standard%202.1.pdf)                           |                                                                                                                                 |                                                                                                                                 |                                                                                                                                   |     |                                                                                                                                    |
| 2.2          | 18-04-2008 |                                                                                                                                           | [P1](https://github.com/reneklootwijk/node-dsmr/blob/master/docs/P1%20Companion%20Standard%202.2.pdf)                           |                                                                                                                                 |                                                                                                                                 |                                                                                                                                   |     |                                                                                                                                    |
| 2.31         | 08-01-2009 |                                                                                                                                           | [P1](https://github.com/reneklootwijk/node-dsmr/blob/master/docs/P1%20Companion%20Standard%202.31.pdf)                          |                                                                                                                                 |                                                                                                                                 |                                                                                                                                   |     |                                                                                                                                    |
| 3.0          | 24-03-2010 | [main](http://77.161.176.191/domoticx/handleidingen/p1-poort/Main%20Document%20DSMR%20v3.0%20%282010-03-24%29%20Netbeheer%20Nederland.7z) | [P1](https://github.com/reneklootwijk/node-dsmr/blob/master/docs/P1%20Companion%20Standard%203.0.pdf)                           |                                                                                                                                 |                                                                                                                                 |                                                                                                                                   |     |                                                                                                                                    |
| 4.0          | 22-04-2011 | [main](https://github.com/matthijskooijman/arduino-dsmr/blob/master/specs/DSMR%20v4.0%20Main%20Document.pdf)                              | [P1](https://github.com/reneklootwijk/node-dsmr/blob/master/docs/P1%20Companion%20Standard%204.0.pdf)                           |                                                                                                                                 |                                                                                                                                 |                                                                                                                                   |     |                                                                                                                                    |
| 4.0.4        | 03-04-2012 |                                                                                                                                           | [P1](https://github.com/reneklootwijk/node-dsmr/blob/master/docs/P1%20Companion%20Standard%204.0.4.pdf)                         |                                                                                                                                 |                                                                                                                                 |                                                                                                                                   |     |                                                                                                                                    |
| 4.0.7        | 14-03-2014 | [main](https://web.archive.org/web/20190524205301/https://www.netbeheernederland.nl/_upload/Files/Slimme_meter_15_91e8f3e526.pdf)         | [P1](https://web.archive.org/web/20190524205310/https://www.netbeheernederland.nl/_upload/Files/Slimme_meter_15_2bff566986.pdf) | [P2](https://web.archive.org/web/20190524205313/https://www.netbeheernederland.nl/_upload/Files/Slimme_meter_15_8b8bc57ddd.pdf) | [P3](https://web.archive.org/web/20190524205318/https://www.netbeheernederland.nl/_upload/Files/Slimme_meter_15_1f3c5c9b2c.pdf) |                                                                                                                                   |     | [notes](https://web.archive.org/web/20190524205321/https://www.netbeheernederland.nl/_upload/Files/Slimme_meter_15_40f025334f.pdf) |
| 4.2.2        | 14-03-2014 | [main](https://web.archive.org/web/20221129154031/https://www.netbeheernederland.nl/_upload/Files/Slimme_meter_15_7b581ff014.pdf)         | [P1](https://web.archive.org/web/20231118174253/https://www.netbeheernederland.nl/_upload/Files/Slimme_meter_15_32ffe3cc38.pdf) | [P2](https://www.netbeheernederland.nl/_upload/Files/Slimme_meter_15_5f06987971.pdf)                                            | [P3](https://web.archive.org/web/20231118174253/https://www.netbeheernederland.nl/_upload/Files/Slimme_meter_15_0e376a0ec9.pdf) | [GPRS](https://web.archive.org/web/20231118174253/https://www.netbeheernederland.nl/_upload/Files/Slimme_meter_15_b4d3ea07ab.pdf) |     |                                                                                                                                    |
| 4.2.3        | 13-02-2019 | [main](https://web.archive.org/web/20231118174517/https://www.netbeheernederland.nl/_upload/Files/Slimme_meter_15_bf3be9c18c.pdf)         |                                                                                                                                 |                                                                                                                                 | [P3](https://web.archive.org/web/20231118174253/https://www.netbeheernederland.nl/_upload/Files/Slimme_meter_15_9e94f87c14.pdf) |                                                                                                                                   |     | [notes](https://web.archive.org/web/20231118174253/https://www.netbeheernederland.nl/_upload/Files/Slimme_meter_15_edb9de8bb4.pdf) |
| 5.0          | 27-05-2014 |                                                                                                                                           | [P1](https://github.com/reneklootwijk/node-dsmr/blob/master/docs/P1%20Companion%20Standard%205.0.pdf)                           |                                                                                                                                 |                                                                                                                                 |                                                                                                                                   |     |                                                                                                                                    |
| 5.0.2        | 26-02-2016 |                                                                                                                                           | [P1](https://web.archive.org/web/20231220023130/https://www.netbeheernederland.nl/_upload/Files/Slimme_meter_15_a727fce1f1.pdf) |                                                                                                                                 |                                                                                                                                 |                                                                                                                                   |     |                                                                                                                                    |
| 6.0.0        | 17-12-2025 |                                                                                                                                           | [X1](https://www.netbeheernederland.nl/sites/default/files/2025-12/dsmr_6.0.0_x1_companion_standard.pdf) |                                                                                                                                 |                                                                                                                                 |                                                                                                                                   |     |                                                                                                                                    |

DSMR 6.0.0 is a *werkversie* (working draft): its foreword states that the standard is still under development and that a final 1.0 release will be translated into English. The X1 customer interface replaces P1 by a wired Ethernet port (RJ45, at least 100BASE-T) with a REST API (historical data) and a WebSocket (realtime data, including a legacy message that follows the DSMR 5.0.2 P1 structure), secured with TLS 1.3; a USB-C port on the gateway can power devices (500 mA / 5 V). According to [Netbeheer Nederland (2024)](https://www.netbeheernederland.nl/artikelen/uit-net-nl/uit-net-nl42-de-vernieuwde-slimme-meter-vernuft-voor-mens-techniek-en-proces), the first meters of this new generation will be installed from 2027. As of 16-12-2026, no newer X1 version or API specification has been published, and the [X1 publication page](https://www.netbeheernederland.nl/publicatie/x1-companion-standard) reports the document as unavailable, although the PDF linked above is still served unchanged.

## DSMR6 and X1

[dsmr6-x1.md](dsmr6-x1.md) brings together what is publicly known about the new DSMR6 generation (*NextGen*) and its X1 customer interface: the ICT specifications of the gateway, including what is still unknown (processor, memory, secure element, cryptography, post-quantum support), the X1 network, access and API specification, the five components and their suppliers, and the timeline towards the planned go-live on 1-7-2027.

## P1 port specifications

[dsmr-p1-specs.csv](dsmr-p1-specs.csv) contains a table with an overview of P1 port specifications for various DSMR versions. 

## Smart Electricity Meters

[dsmr-e-meters.csv](dsmr-e-meters.csv) contains a table with an overview of all smart electricity meters deployed in the Netherlands complying various DSMR versions. The columns `Rejected` and `DSO (yr of removal)` summarise all editions of the rejection lists below; `Population checked` is, where it was not yet known, filled from the population decisions below; `Yr start` and `Yr end` cover at least the full range of build years of all populations in those decisions, both checked populations and populations to be removed (existing values are only widened, never narrowed).

Two tables provide the details, one row per source entry, for meter codes in [dsmr-e-meters.csv](dsmr-e-meters.csv):

* [dsmr-e-meters-rejected.csv](dsmr-e-meters-rejected.csv): rejected meters (*afgekeurde meters*) per grid operator or metering company, build year, rejection year and removal year, from all editions of the RDI overview we could find (2020-07-20 up to 2026-06-10). The RDI list only contains meters that are still installed, so older entries disappear from newer editions; this table keeps them.
* [dsmr-e-meters-populations.csv](dsmr-e-meters-populations.csv): results of the yearly statistical sample checks of meter populations (*populatiebesluit*), control years 2017-2025: population id, build years, population size and result (*Goedgekeurd*, *Afgekeurd adm*, ...), plus the populations that grid operators decided to remove (*landelijk / gedeeltelijk te saneren*).

Notes:
* The `DSMRVersie` column of the meter code register in [issue #3](https://github.com/energietransitie/dsmr-info/issues/3) lists `DSMR 2.2` for several Iskra, Kamstrup and Landis+Gyr meters; P1 telegrams of KA6P and KA6U show DSMR 3.0 (see [issue #1](https://github.com/energietransitie/dsmr-info/issues/1)), so we do not use that column for the P1 DSMR version.
* Meter codes in the register that are clearly not smart meters (e.g. digital meters without communication module, such as Kaifa MB-series, and commercial MID meters such as ABB B2x) are not included.

## Sources

[sources.csv](sources.csv) is a manifest of the sources used to compile the tables: publisher, edition, URL, archive URL, date retrieved and SHA-256 hash.

* We do *not* store copies of sources in this repository, except when the publisher removes earlier versions. The RDI replaces its overview of rejected meters every year under a new URL and the old URLs return 404; we therefore keep copies of all editions we found in [archive/rdi](archive/rdi).
* The population decisions are contractor reports (DNV, Kiwa) with an *all rights reserved* notice, published by Netbeheer Nederland; we only link to them and extract facts. The [population decision for control year 2025](https://www.netbeheernederland.nl/sites/default/files/2026-05/populatiebesluit_kwh_2025_-_final_-_20260320.pdf) (final version 20-03-2026) could not be found on 31-10-2026; it was found on 16-12-2026 and has been added to [dsmr-e-meters-populations.csv](dsmr-e-meters-populations.csv).
* To reproduce the extractions, download the sources to the (git-ignored) folder `downloads/` and run the scripts in [scripts](scripts) (`pip install -r scripts/requirements.txt`).

## Other related overviews and forums
* Milieu Centraal
  * [P1: overview of realtime energy managers](https://web.archive.org/web/20241212211434/https://www.milieucentraal.nl/energie-besparen/inzicht-in-je-energierekening/overzicht-energieverbruiksmanagers/#realtime-verbruik) (Internet Archive, 12-12-2024)
  * [P4: overview of delayed feedback energy managers](https://web.archive.org/web/20241212211434/https://www.milieucentraal.nl/energie-besparen/inzicht-in-je-energierekening/overzicht-energieverbruiksmanagers/#vertraagde-feedback) (Internet Archive, 12-12-2024)
  * Milieu Centraal no longer publishes this product overview: the old URL now redirects to a general [information page on energy managers](https://www.milieucentraal.nl/energie-besparen/inzicht-in-je-energierekening/energieverbruiksmanagers/); the snapshot above is the most recent copy of the overview in the Internet Archive.
* Smart meter manuals
  * [Netbeheer Nederland](https://www.netbeheernederland.nl/veelgestelde-vragen)
  * [Enexis](https://www.enexis.nl/meter/handleiding-slimme-meter)
  * [Liander](https://www.liander.nl/mkb/meters/handleidingen/?field_meter_type_value[0]=2&field_smart_meter_value=1)
  * [Stedin](https://www.stedin.net/slimme-meter/overzicht-handleidingen)
    * [Stedin Zeeland f.k.a. Enduris](https://zeeland.stedin.net/slimme-meter/handleidingen)
  * [Coteq](https://coteqnetbeheer.nl/meters-meterstanden/handleidingen)
  * [RENDO](https://www.rendonetwerken.nl/thuis/meter-meterstanden/#info-handleidingen)
* Forums
  * [Home Automation Domotica Forum Europe, Smart Metering Forum](https://www.domoticaforum.eu/viewforum.php?f=71)
  * [Gathering of Tweakers: Smarthome](https://gathering.tweakers.net/forum/list_topics/140)
    * [Topic: DSMR Standaarden en Open Data over Nederlandse Slimme Meters (in Dutch)](https://gathering.tweakers.net/forum/list_messages/2216566)
    * [Topic: Slimme meter uitlezen via P1-poort (in Dutch)](https://gathering.tweakers.net/forum/list_messages/1578510/146)
  * [Gathering of Tweakers: Duurzame energie en installaties](https://gathering.tweakers.net/forum/list_topics/71)
* Other countries (Belgium, Denmark, Finland, Hungary, Lithuania, Luxemburg, Sweden, Switzerland)
  * [maakjemeterslim.be](https://maakjemeterslim.be/aanbieder#de-p1-poort)
  * [smartgateways.nl](https://smartgateways.nl/en/smart-meter-overview/)
  * [zuidwijk/dsmr](https://github.com/zuidwijk/dsmr)
 
## Features

Ready:

* overview of DSMR versions;
* specifications for the P1 port;
* comprehensive details on over 100 DSMR-standard compliant smart meters in the Netherlands;
* information on the measurement frequency of DSMR5 meters, distinguishing between second-by-second and 10-second interval measurements;
* rejected smart meters per grid operator (RDI, 2020-2026) and results of the yearly sample checks of smart meter populations (2017-2025);
* public information on DSMR6 and the X1 customer interface, including the gateway's ICT specifications.

To-do:

* follow new versions of the X1 Companion Standard and the X1 API specification;
* [get information about a few meters for which we currently only know brand and meter code, nothing more](https://gathering.tweakers.net/forum/list_message/77112824#77112824).  

## Status

Dataset is: _work in progress_ 

## Contributing

If you have additional information, please feel free to send in corrections, updates and additions, preferably as a Pull Requests, or as an issue. via this repository. We're very interested in the meter code, but beware NOT to include your serial number. You may not want to share your smart meter serial number publicly, since using this serial number, anyone who knows your zip code and street address number can register an account with an Overige Diensten Aanbieder (ODA) and get access to your smart  meter readings. 

The meter code and serial number are typically combined in the equipment identifier, which can be found combined in the following places:

1. encoded in the largest barcode on your smart meter enclosure;
2. in the last part of the smart meter identifier plain text printed below the largest barcode on your smart meter enclosure;
3. encoded in the OBIS code `0-0:42.0.0` or `0-0:96.1.1` in P1 telegrams, using a hex encoding (formally known as COSEM octet-string encoding), where each character is represented by two hexadecimal characters. To check, you can use offline browser plugins like [HexString Converter](https://chromewebstore.google.com/detail/hexstring-converter/libajdoapablnccbiakfbjjoofohelah?pli=1).

We advise not to share the serial number or in Pull Request in this GitHub repository. However, please DO include the smart meter code. For example if your equipment identifier is   `E0044123456789012`. Then your P1 telegram will have a line reading `0-0:96.1.1(4530303434313233343536373839303132)`. Before you share it, please replace it by `0-0:96.1.1(4530303434***)`, so you actually only share the smart meter code `E0044`, which indicates the type of the smart meter, and not your serial number. 

If the text below the largest barcode starts with an E, then the following 4 digits are part of the meter code and the digits following contain the serial number. If the text below the largest barcode does NOT start with an E, then the first 4 characters (which may be letters and/or digits) are the meter code and the digits following contain the serial number.

## License

Copyright © 2026 Henri ter Hofte. This data is made available under [CC BY 4.0](./LICENSE.md).

This repository is a fork of [energietransitie/dsmr-info](https://github.com/energietransitie/dsmr-info). The earlier versions, up to and including commit [a2bf27a](https://github.com/energietransitie/dsmr-info/commit/a2bf27a) (2023-2025), were made available under [CC BY 4.0](./LICENSE.md) by the [Research group Energy Transition, Windesheim University of Applied Sciences](https://windesheim.nl/energietransitie).

Copies of third-party sources in [archive](archive) are not covered by this licence; they remain subject to the terms of their publishers (see [sources.csv](sources.csv)).

## Credits

Author:

* Henri ter Hofte · [@henriterhofte](https://github.com/henriterhofte)

The earlier versions of this repository were developed by the [Research group Energy Transition, Windesheim University of Applied Sciences](https://windesheim.nl/energietransitie) and published at [energietransitie/dsmr-info](https://github.com/energietransitie/dsmr-info); this fork builds on that work.

I gratefully acknowlegde the efforts of the authors of the following smart meter resources:

* [Netbeheer Nederland dossier slimme meter: documenten ](https://web.archive.org/web/20231118174245/https://www.netbeheernederland.nl/dossiers/slimme-meter-15/documenten)
* [P1 poort slimme meter (hardware) on domoticx.com](https://domoticx.com/p1-poort-slimme-meter-hardware/)
  * [overview of DSMR standards](http://domoticx.phoenixinteractive.nl/handleidingen/p1-poort)
* [Slimme meter overzicht](https://smartgateways.nl/overzicht-slimme-meters/)
* [node-dsmr/docs](https://github.com/reneklootwijk/node-dsmr/), by [@rekeklootwijk](https://github.com/reneklootwijk)
  * [DSMR P1 standard documents](https://github.com/reneklootwijk/node-dsmr/tree/master/docs)
* [arduino-dsmr](https://github.com/matthijskooijman/arduino-dsmr), by [@matthijskooijman](https://github.com/matthijskooijman)
  * [DSMR standard documents](https://github.com/matthijskooijman/arduino-dsmr)
* [Rejected electricity meters](https://www.rdi.nl/documenten/2018/juli/16/overzicht-afgekeurde-meters), by the Rijksinspectie Digitale Infrastructuur (RDI)
* [Population decisions kWh meters](https://www.netbeheernederland.nl/publicatie/populatiebesluit-kwh-kv-2024), by Netbeheer Nederland

I am also grateful for contributions of the people below; [contributors.csv](contributors.csv) records who contributed what, and via which channel. If you contributed but prefer not to be named, please let us know.

* [@277r](https://github.com/277r)
* [AirwinB](https://tweakers.net/gallery/259529)
* [DanTm](https://tweakers.net/gallery/58928/)
* [@GerwintenHave](https://github.com/GerwintenHave)
* [maarten_nl](https://tweakers.net/gallery/519910/)
* [martijn_van_eck](https://tweakers.net/gallery/638943/)
* [michels911](https://tweakers.net/gallery/406121)
* [_Proton](https://tweakers.net/gallery/430617/)
* [rduivenvoorde](https://github.com/rduivenvoorde)
* [@Rengerams](https://github.com/Rengerams)
* [Scatman_II](https://tweakers.net/gallery/42833)

