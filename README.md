# College rank and SAT-adjusted CS earnings

![Rank and earnings gaps](outputs/rank-gap.svg)

Each point compares one school's four-year median CS earnings with a leave-one-school-out prediction from fall 2014 SAT Math. The matched sample has 50 schools. School-wide SAT scores approximate incoming preparation. These descriptive gaps cannot identify causal college effects.

## Reproduce

From the repository root, run Python 3.11 or newer. The prepared CSV files are included. Run the following to reproduce the predictions and scatterplot.

    python work/model.py
    python work/plot_gap.py

To also rebuild the starting earnings and SAT data, download the [October 2026 College Scorecard field-of-study archive](https://ed-public-download.scorecard.network/downloads/Most-Recent-Cohorts-Field-of-Study_10152026.zip) as work/fos.zip and [IPEDS fall 2014 admissions](https://nces.ed.gov/ipeds/datacenter/data/ADM2014.zip) as work/adm.zip, then run python work/graph.py before the two commands above. The SAT analysis requires at least 50% submission. The ranking input comes from the [historical U.S. News archive](https://github.com/frishberg/Archive-of-US-News-College-Rankings), compiled by Aron Frishberg using sources including Andrew G. Reiter. Only numeric entries in the 2014 National Universities column are used.
