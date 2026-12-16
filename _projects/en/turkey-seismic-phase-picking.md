---
layout: project
lang: en
title: "Development of a Transformer-Based Domain-Generalizable Phase Picking Model Tailored to the Turkish Seismic Network"
description: A TÜBİTAK 3501 project developing a Transformer-based seismic phase picker adapted to the characteristics of the Turkish seismic network.
project_id: turkey-seismic-phase-picking
project_status: accepted
status_label: Awarded; contract in progress
program: TÜBİTAK 3501 Career Development Program
project_number: 226E279
role: Principal Investigator
period: Contract process in progress
thumbnail: /assets/img/news/3501-faz-yakalama.webp
permalink: /en/projects/turkey-seismic-phase-picking/
---

Accurate and rapid identification of P and S phases is fundamental to earthquake origin-time, hypocenter, and magnitude estimation. Existing deep-learning pickers can lose accuracy across networks, sensors, tectonic regions, and noise conditions.

An earlier study using approximately 1.7 million phase picks from 389 Marmara earthquakes (2015–2025) found substantial differences between P- and S-phase performance across seven models and multiple pretrained checkpoints. This project targets those distribution shifts with a Transformer-based picker designed for the Turkish seismic network.

## Research approach

A multi-scale 1D-CNN and linear-attention Transformer will produce phase-specific representations. Domain-adversarial components will model network, tectonic-region, and sensor-family shifts while conditioning on P/S task information. Signal-to-noise ratio will be retained as a reporting and ablation dimension, and optimization will consider worst-domain risk alongside average performance.

The model will report phase-presence probabilities separately from conditional arrival-time distributions. AFAD catalog data will support a reproducible 2000–2026 national event manifest; STEAD and INSTANCE will be used only for global pretraining, with Turkish data reserved for source-domain training, validation, and independent target-domain testing.

## Expected contribution

The project aims to produce a validated research component and a versioned national benchmark protocol. It does not claim direct early-warning deployment or institutional integration; each methodological contribution will be evaluated through separate ablation experiments.
