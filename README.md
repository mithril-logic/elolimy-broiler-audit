# Duplicated and altered control and trial tables across broiler papers in *Poultry Science* and *Veterinary Medicine and Science*

**Author:** lordmaster (mithril-logic)

This repository documents three clusters of duplicated or altered growth-performance tables in broiler papers that share authors (including E. A. Ashour, M. E. Abd El-Hack, A. A. Swelum and, on several, A. A. Elolimy). Every number below is parsed directly from the unmodified Europe PMC full-text XML files bundled in [`data/`](data/), and every claim is re-checked by [`scripts/reproduce.py`](scripts/reproduce.py). The observations describe the published tables; they do not attribute intent to any individual.

## Papers

| Short name | Citation | DOI | PMCID | Status (Crossref, 21 Dec 2026) |
|---|---|---|---|---|
| **104519** | El-Abbasy MM, Aldhalmi AK, Ashour EA, Bassiony SS, Kamal M, Alqhtani AH, Abou-Kassem DE, Elolimy AA, Abd El-Hack ME, Swelum AA. Enhancing broiler growth and carcass quality: impact of diets enriched with *Moringa oleifera* leaf powder conjugated with zinc nanoparticles. *Poult Sci.* 2025;104(1):104519. | [10.1016/j.psj.2024.104519](https://doi.org/10.1016/j.psj.2024.104519) | PMC11720603 | not retracted |
| **104396** | Deeb SE, Ashour EA, Abd El-Hack ME, Abou El-Maaty M, Youssef IM, Adil S, Elolimy AA, Swelum AA. Impacts of dietary different levels of thyme leave powder as a natural growth promoter on growth performance, carcass characteristics, and blood indices of broilers. *Poult Sci.* 2024;103(12):104396. | [10.1016/j.psj.2024.104396](https://doi.org/10.1016/j.psj.2024.104396) | PMC11567014 | **retracted** (notice 12 Sep 2026, *Poult Sci.* 105(11):107588) |
| **104689** | Ashour EA, Aldhalmi AK, Elolimy AA, Madkour M, Elsherbeni AI, Alqhtani AH, Khan IM, Swelum AA. Optimizing broiler performance, carcass traits, and health: evaluating thyme and/or garlic powders as natural growth promoters in antibiotic-free diets. *Poult Sci.* 2025;104(2):104689. | [10.1016/j.psj.2024.104689](https://doi.org/10.1016/j.psj.2024.104689) | PMC11733046 | **retracted** (notice 12 Sep 2026, *Poult Sci.* 105(11):107587) |
| **104521** | Ashour EA, Aldhalmi AK, Kamal M, Salem SS, Mahgoub SA, Alqhtani AH, Madkour M, Elolimy AA, Abd El-Hack ME, Swelum AA. The efficacy of Artichoke leaf extract conjugated with organic zinc nanoparticles on growth, carcass traits and blood biochemical parameters of broilers. *Poult Sci.* 2025;104(1):104521. | [10.1016/j.psj.2024.104521](https://doi.org/10.1016/j.psj.2024.104521) | PMC11720609 | not retracted |
| **105087** | Negm MH, Aldhalmi AK, Ashour EA, Mohamed LA, Youssef IM, Kamal M, Elolimy AA, Mahgoub SA, Abd El-Hack ME, Swelum AA. Consequences of dietary olive leaf powder supplementation on growth performance, carcass traits, blood biochemical parameters and gut microbiota in broilers. *Poult Sci.* 2025;104(6):105087. | [10.1016/j.psj.2025.105087](https://doi.org/10.1016/j.psj.2025.105087) | PMC12002778 | not retracted |
| **vms3.70397** | Negm MH, Aldhalmi AK, Ashour EA, Mohamed LA, Kamal M, Rashad A, Khan MMH, Abd El-Hack ME, Swelum AA. Growth, Carcass Traits, Blood Chemistry and Gut Microbiota in Broiler Chickens Fed Diets Enriched With Garden Cress Seed Powder as a Natural Growth Enhancer. *Vet Med Sci.* 2025;11(3):e70397. | [10.1002/vms3.70397](https://doi.org/10.1002/vms3.70397) | PMC12077762 | not retracted |
| **105085** | Abd El-Hack ME, Aldhalmi AK, Ashour EA, Kamal M, Khan MMH, Swelum AA. The effects of formic acid or herbal mixture on growth performance, carcass quality, blood chemistry, and gut microbial load in broiler chickens. *Poult Sci.* 2025;104(6):105085. | [10.1016/j.psj.2025.105085](https://doi.org/10.1016/j.psj.2025.105085) | PMC12018096 | not retracted |
| **103973** | Abd El-Hack ME, Ashour EA, Youssef IM, Elsherbeni AI, Tellez-Isaias G, Aldhalmi AK, Swelum AA, Farag SA. Formic acid as an antibiotic alternative in broiler diets: effects on growth, carcass characteristics, blood chemistry, and intestinal microbial load. *Poult Sci.* 2024;103(9):103973. | [10.1016/j.psj.2024.103973](https://doi.org/10.1016/j.psj.2024.103973) | PMC11264167 | not retracted |
| **105050** | Ashour EA, Al-Ardhi SA, Abd El-Hack ME, Elsherbeni AI, Elolimy AA, Madkour M, Tufarelli V, Swelum AA. Effects of lactic acid and herbal blend as antibiotic alternatives on growth, carcass traits, blood chemistry, and microbial load in broiler chickens. *Poult Sci.* 2025;104(5):105050. | [10.1016/j.psj.2025.105050](https://doi.org/10.1016/j.psj.2025.105050) | PMC11979515 | **retracted** (notice 12 Sep 2026, *Poult Sci.* 105(11):107589) |

## Summary

* **Cluster 1 (strong).** The control group of 104519 (Moringa/ZnNPs) has the same values as the control groups of the retracted 104396 and 104689 through day 15. After that its body weights are the retracted papers' control weights plus exactly 90.00 g (day 30) and 130.00 g (day 38), and its later gain and feed-intake values differ by round amounts as well (+6.00, +5.00, +2.00, and +5.99).
* **Cluster 2 (strong).** One live-body-weight series (45.29 / 169.8x / 412.50 / 923.17 / 1597.98 g on days 0, 7, 14, 21, 28) is the control in 104521 and in vms3.70397, and is the row labelled "2.0" in the 105087 body-weight table. In 105087 the 0.0 and 2.0 labels of that table are swapped relative to its own gain table, so the series is 105087's control too. The day-31 weights of this series differ in all three papers: 1890.90, 1900.96 and 1889.15 g.
* **Cluster 3 (strong for reuse, moderate-to-strong for alteration).** The formic-acid groups Form 2 and Form 4 of 105085 (a 32-day trial) have exactly the body weights reported for FA2 and FA4 at weeks 3 and 5 in 103973 (reported as a 5-week trial), which 105085 does not cite. The negative-control final weight differs by exactly +1.00 g. 103973's own gain columns show that its "5-week" final weights were computed over 32 days.

In each cluster, the pattern is the same: values that agree to 0.01 g at early time points, followed by later values that differ by round amounts or split into different endpoints. An undisclosed but genuine shared control flock would agree at every time point. Honest measurement or rounding error would not reproduce another paper's means to 0.01 g across several time points and variables and then add round numbers. The evidence therefore indicates that the later control or trial values are not independent measurements. Secondary observations that have innocent explanations are listed separately at the end of each cluster.

---

## Cluster 1: Poultry Science 104519 vs retracted 104396 and 104689

All three papers describe the same design: 264 one-day-old Ross 308 chicks, 4 groups × 6 replicates × 11 chicks, 38 days, at the Zagazig University poultry farm. The control group of 104519 is "0.0 ZnNPs-MLPE" (Tables 2, 3, 5 and 6). The overlap between the controls of 104396 and 104689 is already public (a PubPeer comment of 13 Sep 2026 and the retraction notices). 104519 is not retracted.

![Cluster 1](figures/cluster1_104519_control_offsets.png)

| Control variable | 104519 | 104396 (retracted) | 104689 (retracted) | 104519 − 104396 | 104519 − 104689 |
|---|---:|---:|---:|---:|---:|
| LBW d1 (g) | 45.27 | 45.27 | 45.27 | +0.00 | +0.00 |
| LBW d15 (g) | 438.86 | 438.86 | 438.86 | +0.00 | +0.00 |
| LBW d30 (g) | 1169.55 | 1079.55 | 1079.55 | **+90.00** | **+90.00** |
| LBW d38 (g) | 1786.91 | 1656.91 | 1656.91 | **+130.00** | **+130.00** |
| BWG 1-15 (g/d) | 26.24 | 26.24 | 26.24 | +0.00 | +0.00 |
| BWG 16-30 (g/d) | 48.71 | 42.71 | 42.71 | **+6.00** | **+6.00** |
| BWG 31-38 (g/d) | 77.17 | 72.17 | 72.17 | **+5.00** | **+5.00** |
| BWG 1-38 (g/d) | 47.07 | 42.41 | 42.41 | +4.66 | +4.66 |
| FI 1-15 (g/d) | 32.80 | 32.80 | 32.80 | +0.00 | +0.00 |
| FI 16-30 (g/d) | 70.09 | 70.09 | 70.09 | +0.00 | +0.00 |
| FI 31-38 (g/d) | 149.14 | 143.15 | 149.15 | +5.99 | −0.01 |
| FI 1-38 (g/d) | 84.01 | 82.01 | 84.01 | **+2.00** | +0.00 |
| AST | 147.20 | 147.20 | 147.20 | +0.00 | +0.00 |
| IgM | 275.57 | 275.57 | 275.57 | +0.00 | +0.00 |
| HDL | 45.69 | 45.69 | 41.52 | +0.00 | +4.17 |

Notes:
* The gain offsets follow arithmetically from the weight offsets: 90.00 / 15 days = 6.00 g/d, and (130.00 − 90.00) / 8 days = 5.00 g/d. Each paper's BWG 16-30 and 31-38 recompute from its own body weights, so the changed weights were carried through the gain columns.
* The two retracted papers agree with each other on every control body-weight and gain value. Their feed intake differs in the last period: 104396 reports FI 31-38 = 143.15 and FI 1-38 = 82.01, while 104689 reports 149.15 and 84.01. The 104519 control matches 104689's late feed intake (149.14 vs 149.15; 84.01) and differs from 104396's by +5.99 and +2.00.
* The overall gain BWG 1-38 differs by +4.66, not a round number. 104519's value equals (1786.91 − 45.27) / 37 = 47.07, whereas the retracted papers' value equals (1656.91 − 45.27) / 38 = 42.41.

**Assessment.** A genuinely shared control flock, even if undisclosed, would give the same values at every time point. It cannot give values that are identical up to day 15 and then higher by exactly 90.00 g and 130.00 g. The later control values in 104519 are the retracted control values with round numbers added. This cannot be honest error or a shared control: the 104519 control data are not independent measurements.

**Secondary (not counted):** the basal-diet composition in Table 1 is the same in 104519, 104396, 104689 and 104521. Reusing a diet formulation is innocent.

---

## Cluster 2: Poultry Science 104521, 105087 and Veterinary Medicine and Science e70397

All three papers describe 210 Arbor Acres chicks, 3 groups (0.0, 1.0, 2.0) × 7 replicates × 10 chicks, over 31 days, testing three different additives (artichoke leaf extract + ZnO nanoparticles; olive leaf powder; garden cress seed powder). Ashour, Aldhalmi, Abd El-Hack and Swelum are authors on all three.

![Cluster 2](figures/cluster2_shared_control_series.png)

| Live body weight (g) | 104521 control (0.0), Table 2 | vms3.70397 control (0.0), Table 3 | 105087 row labelled "2.0", Table 3 | 105087 row labelled "0.0", Table 3 |
|---|---:|---:|---:|---:|
| Initial (d0) | 45.29 | 45.29 | 45.29 | 44.81 |
| d7 | 169.80 | 169.81 | 169.81 | 170.09 |
| d14 | 412.50 | 412.50 | 412.50 | 388.94 |
| d21 | 923.17 | 923.17 | 923.17 | 901.35 |
| d28 | 1597.98 | 1597.98 | 1597.98 | 1574.71 |
| **d31** | **1890.90** | **1889.15** | **1900.96** | 1895.29 |

**Swapped labels in 105087.** The body-weight-gain (BWG) row labelled 0.0 in 105087 Table 4 is exactly the gain recomputed from the body-weight row labelled 2.0 in Table 3, and the reverse also holds:

| 105087 BWG (g/d) | 1-7 | 8-14 | 15-21 | 22-28 | 29-31 | 1-31 |
|---|---:|---:|---:|---:|---:|---:|
| Reported, row labelled 0.0 | 17.79 | 34.67 | 72.95 | 96.40 | 100.99 | 59.86 |
| Recomputed from LBW row labelled 2.0 | 17.79 | 34.67 | 72.95 | 96.40 | 100.99 | 59.86 |
| Reported, row labelled 2.0 | 17.90 | 31.26 | 73.20 | 96.20 | 106.86 | 59.69 |
| Recomputed from LBW row labelled 0.0 | 17.90 | 31.26 | 73.20 | 96.19 | 106.86 | 59.69 |

So the 0.0 and 2.0 labels in the 105087 body-weight table are swapped relative to its own gain table. By its gain and feed-intake tables, the shared series is the 105087 control. Consistent with that, the 105087 control feed intake (Table 5: 28.04, 52.97, 86.04, 126.36, 129.01, 84.48) matches the 104521 control feed intake (Table 4: 28.04, 52.97, 86.04, 126.36, 129.00, 84.48), apart from 129.01 vs 129.00. The 104521 control gains for days 8-14, 15-21 and 22-28 (34.67, 72.95, 96.40) also match the 105087 BWG row labelled 0.0.

**Day 31.** Each paper's gain for days 29-31 for this series recomputes from its own day-31 weight: (1890.90 − 1597.98) / 3 = 97.64 (104521), (1900.96 − 1597.98) / 3 = 100.99 (105087, row labelled 0.0), and (1889.15 − 1597.98) / 3 = 97.06 (vms3.70397). The three different day-31 weights were therefore carried through each paper's gain table.

**Assessment.** Independent flocks cannot agree to 0.01 g at days 0, 14, 21 and 28 (the day-7 values differ by only 0.01 g). One shared control flock, even if undisclosed, would have one day-31 weight, not three. The control data in at least two of the three papers are therefore not genuine independent measurements, and this cannot be honest error. The pattern matches Cluster 1: identical early, altered late.

**Secondary (not counted):** the vms3.70397 control feed intake (28.14, 52.93, 86.11, 126.23, 129.11, 84.50) is close to, but not the same as, the other two controls. Several of the vms3.70397 control gains also do not recompute exactly from its own weights (for example, 17.68 reported vs 17.79 recomputed for days 1-7).

---

## Cluster 3: Poultry Science 105085, 103973 and retracted 105050

* 105085: formic acid or herbal mixture, 360 Ross 308 chicks, 6 groups × 6 replicates × 10, **32-day** trial.
* 103973: formic acid, 300 Ross 308 chicks, 5 groups × 6 replicates × 10, described as a **five-week** trial (grower feed "22–35 d").
* 105050: lactic acid + herbal blend, 360 Ross 308 chicks, 32-day trial, **retracted**.

![Cluster 3](figures/cluster3_formic_acid_reuse.png)

| Body weight (g) | 105085 (Table 2) | 103973 (Table 2) | 105050 (Table 2, retracted) |
|---|---:|---:|---:|
| Form 2 / FA2, d21 / wk 3 | **951.50** | **951.50** | — |
| Form 4 / FA4, d21 / wk 3 | **977.57** | **977.57** | — |
| Form 2 / FA2, d32 / wk 5 | **1886.72** | **1886.72** | — |
| Form 4 / FA4, d32 / wk 5 | **1988.94** | **1988.94** | — |
| Form 2 / FA2, d1 / wk 0 | 45.80 | 45.80 | — |
| PC, d32 / wk 5 | 2025.33 | 2025.33 | 2025.33 |
| NC, d32 / wk 5 | 1939.46 | 1938.46 | 1938.46 |
| NC, d21 / wk 3 | 971.02 | 983.22 | 971.00 |
| PC, d21 / wk 3 | 957.44 | 981.83 | 957.34 |

* The Form 2 / Form 4 body weights of 105085 at days 21 and 32 are identical to the FA2 / FA4 weights of 103973 at weeks 3 and 5. 105085 does not cite 103973, and neither paper says that its groups come from a shared or earlier trial.
* NC at the end: 1939.46 in 105085 vs 1938.46 in 103973 and 105050, a difference of exactly +1.00 g. PC at the end is 2025.33 in all three.
* NC and PC at day 21: 105085 vs 105050 differ by +0.02 g (971.02 vs 971.00) and +0.10 g (957.44 vs 957.34). The 103973 week-3 NC and PC values (983.22, 981.83) are different. 105085 and 105050 also share NC BWG 1-21 = 44.08 and BWG 22-32 = 87.95.

**103973's "5-week" gains were computed over 32 days.** 103973 reports a five-week experiment and labels its last columns "5 wk". Its gain columns, however, fit a final weighing on day 32:

| 103973 group | LBW wk 0 → wk 5 | Reported "0-5 wk" BWG | (wk5 − wk0) / 35 | (wk5 − wk0) / 32 | LBW wk 4 → wk 5 | Reported "4-5 wk" BWG | (wk5 − wk4) / 7 | (wk5 − wk4) / 4 |
|---|---|---:|---:|---:|---|---:|---:|---:|
| NC | 45.33 → 1938.46 | 59.16 | 54.09 | 59.16 | 1662.33 → 1938.46 | 69.03 | 39.45 | 69.03 |
| PC | 45.67 → 2025.33 | 61.87 | 56.56 | 61.86 | 1679.00 → 2025.33 | 86.59 | 49.48 | 86.58 |
| FA2 | 45.80 → 1886.72 | 57.53 | 52.60 | 57.53 | 1613.33 → 1886.72 | 68.35 | 39.06 | 68.35 |
| FA4 | 44.60 → 1988.94 | 60.76 | 55.55 | 60.76 | 1671.19 → 1988.94 | 79.44 | 45.39 | 79.44 |
| FA6 | 45.87 → 1978.00 | 60.38 | 55.20 | 60.38 | 1614.83 → 1978.00 | 90.80 | 51.88 | 90.79 |

The gains for weeks 0-1 through 3-4 recompute over 7-day weeks, so week 4 is day 28. The "4-5 wk" gain then fits a 4-day interval (day 28 to day 32), and the "0-5 wk" gain fits 32 days. This holds for all five groups, within 0.01 rounding. So the final weights that 103973 labels "5 wk" correspond to day 32, the same endpoint as the 32-day trial in 105085.

**Assessment.** The same formic-acid group values are reported as parts of separate trials with different stated durations, without disclosure. If 105085 and 103973 were the same trial published twice (duplicate publication), that would explain the identical Form 2 / Form 4 rows, but not the NC and PC values that differ at day 21 / week 3, or the NC final weight that differs by exactly +1.00 g. The reuse itself is strong evidence. The small offsets are moderate-to-strong evidence of alteration.

**Secondary (not counted):** in 105085, the HM6 body weight at day 21 is printed as "691.00", which does not fit its own BWG 1-21 of 43.59 ((691.00 − 45.61) / 21 = 30.73). A value of 961.00 would give 43.59, so this is probably a typo.

---

## Data and checksums

The nine bundled files are unmodified Europe PMC full-text XML files (about 1.26 MB in total). They were downloaded from `https://www.ebi.ac.uk/europepmc/webservices/rest/<PMCID>/fullTextXML`. On 21 Dec 2026, freshly downloaded copies were byte-identical to the bundled files. The full list is in [`data/MANIFEST.md`](data/MANIFEST.md), and the checksums are in [`data/SHA256SUMS`](data/SHA256SUMS).

| File | Paper | DOI | Bytes | SHA-256 | Europe PMC URL |
|---|---|---|---:|---|---|
| `data/PMC11720603.xml` | 104519 | 10.1016/j.psj.2024.104519 | 115567 | `6e58f36a61a6c5f2ca9e85c003980c56ad79429a9280202e71d2d77f112970a0` | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11720603/fullTextXML |
| `data/PMC11567014.xml` | 104396 (retracted) | 10.1016/j.psj.2024.104396 | 156766 | `95f0db2bc7b6d2cb99450aff6949d7b7df8bc9aeb1ae2e45bd18c2b7b7cf4405` | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11567014/fullTextXML |
| `data/PMC11733046.xml` | 104689 (retracted) | 10.1016/j.psj.2024.104689 | 149829 | `5599ae8b74e51fe3a745002473d922ec94458111a0e9374babc5fd48dec60c18` | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11733046/fullTextXML |
| `data/PMC11720609.xml` | 104521 | 10.1016/j.psj.2024.104521 | 120416 | `e6efe1c501f72e5d2472e07e2b035ba9d63863eac566bdf5ed18190c9f36e837` | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11720609/fullTextXML |
| `data/PMC12002778.xml` | 105087 | 10.1016/j.psj.2025.105087 | 157135 | `2d8c90dabf3b75217de5a37f4b5af7706bb049c82e66e7b330b92af83385c333` | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12002778/fullTextXML |
| `data/PMC12077762.xml` | vms3.70397 | 10.1002/vms3.70397 | 174325 | `ceca658c543ca1e4783afadc002c3b89d2aa7389c1e224e2211ec7d63f0ec529` | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12077762/fullTextXML |
| `data/PMC12018096.xml` | 105085 | 10.1016/j.psj.2025.105085 | 128270 | `48232be4b518367288f451fff86df5a40eb0428701b5942a8c0201c0af6c11ba` | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12018096/fullTextXML |
| `data/PMC11264167.xml` | 103973 | 10.1016/j.psj.2024.103973 | 113712 | `ec6356b3499dc0e850d14de78b0061a51e9999b32cc0b4ce27fc5b61f6acc7ef` | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11264167/fullTextXML |
| `data/PMC11979515.xml` | 105050 (retracted) | 10.1016/j.psj.2025.105050 | 142020 | `0ee76e424062ac063608ad7d5e8d603f2692262c9ac981a740957fd6c7c01f2d` | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11979515/fullTextXML |

## Reproducing

```bash
git clone https://github.com/mithril-logic/elolimy-broiler-audit
cd elolimy-broiler-audit
python3 scripts/reproduce.py             # verifies checksums and re-parses every table value above
pip install -r scripts/requirements.txt
python3 scripts/reproduce.py --figures   # also regenerates the three figures in figures/
```

The checks use only the Python standard library. The script exits with status 0 only if all 65 checks pass, and prints `65/65 checks passed`. `matplotlib` and `numpy` are needed only for `--figures`.

## Repository layout

```
README.md                 this write-up
figures/                  evidence figures (regenerated by scripts/reproduce.py --figures)
scripts/reproduce.py      verification script
scripts/requirements.txt  Python dependencies (figures only)
data/                     unmodified Europe PMC full-text XML for the nine papers
data/MANIFEST.md          file list, papers, DOIs, sizes, SHA-256, Europe PMC URLs
data/SHA256SUMS           SHA-256 checksums of the bundled XML files
```

## Provenance note

The PubPeer status of these papers was last checked by browser on 15-16 Dec 2026, when none of 104519, 104521, 105087, vms3.70397, 105085 or 103973 had a PubPeer page. Retraction status was re-checked on Crossref on 21 Dec 2026.
