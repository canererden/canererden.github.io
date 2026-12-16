---
layout: project
lang: en
title: "Development of a Machine Learning-Based System for Determining Earthquake Source Parameters (QuakeMLab)"
description: A TÜBİTAK 1001-UDAP project integrating automated seismic phase picking, event association, earthquake location, and magnitude estimation.
project_id: quakemlab-earthquake-source-parameters
project_status: completed
status_label: Completed
program: TÜBİTAK 1001-UDAP National Earthquake Research Program
project_number: 124E294
role: Researcher
thumbnail: /assets/img/news/udap-quakemlab.webp
permalink: /en/projects/quakemlab-earthquake-source-parameters/
---

QuakeMLab combines deep-learning-based P- and S-phase picking, event association, earthquake location, magnitude estimation, and real-time result publication. The system was operated in the Marmara and Southern Aegean regions.

## System components

- **Phase picking:** PhaseNet via SeisBench
- **Event association:** PyOcto
- **Location:** HYPOINVERSE with regional velocity models
- **Magnitude:** Wood–Anderson local magnitude and spectral moment magnitude for larger events

## Operational results

The system catalogued 680 earthquakes during live operation in the Southern Aegean and Marmara regions. For live events, the median time from origin to notification was 49 seconds in Marmara; 71.8% of events matched independent catalogs.
