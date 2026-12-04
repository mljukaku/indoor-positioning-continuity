# Indoor positioning continuity

[![Zenodo dataset v2.0](https://zenodo.org/badge/DOI/10.5281/zenodo.24816586.svg)](https://doi.org/10.5281/zenodo.24816586)

A pedestrian needs a position at the doorway. A robot needs to know when it is back on the building map. A small average error can hide a missing update at either moment.

This repository demonstrates how to distinguish a missing position, a position outside the accuracy limit and a position whose accuracy could not be checked. It accompanies the [research data and replay code](https://zenodo.org/records/24816586) by **Muhammed Luqman Jukaku and Shayan Mohammed**.

## Try the doorway example

Run these commands from a local copy of this repository with Python 3.9 or newer. The example needs no third-party packages or downloads.

~~~sh
python3 doorway.py
~~~

A synthetic trial requires one position each second. Two positions are missing, one is outside the 1 m limit and two lack a reference.

| Question | Result |
| --- | ---: |
| How many delivered positions passed when accuracy could be checked? | 5 of 6 |
| How many deadlines with a reference were met? | 5 of 8 |
| How many of all ten deadlines were met? | 5 to 7 of 10 |

The longest output gap lasts two seconds. With two consecutive passes required, verified recovery starts at 4 s and is confirmed at 5 s. The two unchecked updates explain the range.

## Reproduce the recorded results

~~~sh
python3 reproduce.py results
~~~

Choose a new output directory each time. The runner downloads the version 2.0 ZIP from Zenodo, verifies its SHA-256 checksum before running the archived analysis and compares three generated CSV files with the published copies. If you already have the [ZIP](https://zenodo.org/records/24816586/files/Indoor_Positioning_Continuity_Data_and_Code.zip?download=1), use it offline.

~~~sh
python3 reproduce.py offline-results --archive Indoor_Positioning_Continuity_Data_and_Code.zip
~~~

| File in the checks folder | What to look for |
| --- | --- |
| Common_denominator.csv | Across ten runs, the early alignment changed the pass fraction by a median of +0.5 percentage points relative to fixed start alignment. Each run uses the same 987 scheduled pairs. |
| Nearby_limits.csv | In Run 7, the whole-trajectory fit delayed two-pass confirmation by 1.24 to 1.51 s across nine limits from 0.48 to 0.52 m. This was a post hoc check. |
| Run7_errors.csv | At pairs 345 and 346 the fitted errors were just below 0.50 m. |

Run 7 was the only confirmed return to the original map in ten runs. Image timestamps do not establish when the application received a position. The whole-trajectory fit uses reference positions retrospectively.

### Check all 15 recovery comparisons

With NumPy installed, run:

~~~sh
python3 reproduce.py full-results --full
~~~

This reanalyzes saved outputs. To run the tracker again, follow `05_Reproduction_Code/Replay_Guide.txt` in the extracted archive. Fresh tracking runs may differ. The archive also contains screening records and evidence for 20 transition reports and 13 reports of indoor visual tracking loss.

## Citation and reuse

Cite [Zenodo version 2.0](https://doi.org/10.5281/zenodo.24816586) for these results. The [all-versions DOI](https://doi.org/10.5281/zenodo.24800913) points to the latest release. See [CITATION.cff](CITATION.cff) for citation metadata.

The archived research data are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [ORB-SLAM3](https://github.com/UZ-SLAMLab/ORB_SLAM3) modifications are covered by GPLv3. See the archive’s 06_Software_Attribution folder for the license and changes. Third-party recordings and papers are not redistributed here.
