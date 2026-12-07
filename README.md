# Nature-based and engineered solutions for urban heat — review data and code

Data and code for the systematic review **"Nature-based and engineered solutions for urban heat: a systematic review of cooling performance, trade-offs, costs and real-world implementation"** (Islam & Ahmed, submitted to *Building and Environment*).

The review synthesises 277 documents (209 primary studies, 40 reviews, 28 grey-literature items) on ten urban cooling solution families and extracts 181 primary cooling values from 113 studies.

## Contents

| Path | Description |
|---|---|
| `data/S0_screening_list.csv` | 363 records eligible for full-text retrieval, with evidence tier, solution family and download status |
| `data/S1_corpus_coded.csv` | 277 included documents with DOI and coded solution family, document type, evidence method, region, country, Köppen–Geiger climate group, year and journal |
| `data/S2_cooling_values.csv` | 181 extracted cooling values: largest reported reduction per study, solution and metric (°C; positive = cooling, negative = warming), with metric, method, scale and climate |
| `data/S3_summary_by_solution_metric.csv` | Count, median and range of values by solution and metric |
| `data/Table1_cooling_summary.csv` | Manuscript Table 1 |
| `data/within_study_pairs.csv` | 16 surface–air pairs from the same study and measure (Fig. 9b) |
| `data/review_coverage.csv` | Topic coverage of 17 earlier reviews (Fig. 1): 2 = substantive, 1 = partial, 0 = none |
| `data/suitability_matrix.csv` | Authors' qualitative suitability ratings (Fig. 12): 3 = high, 2 = medium, 1 = low |
| `data/Supplementary_Data_S1-S3.xlsx` | Supplementary Data file submitted with the manuscript |
| `code/` | Scripts for text extraction, metadata, candidate-sentence extraction, coding and figures |
| `figures/` | Final manuscript figures (Fig01–Fig14) and graphical abstract |

Codes in `S2_cooling_values.csv`: **sol** TRE trees, PRK parks, GRW green roofs/walls, BLU blue spaces, NBS integrated nature-based solutions, CRW cool roofs/walls, CPV cool pavements, RAD radiative and advanced materials, MSP misting/shade/PV; **metric** Ta air temperature, LST satellite land surface temperature, Ts surface temperature, MRT mean radiant temperature, PET, UTCI, Comfort (WBGT); **method** F field, S simulation, R remote sensing; **scale** M material/building, C street/canyon, N neighbourhood/park, U city/region.

## Workflow

Run the scripts from `code/` in order. Steps 1–5 need the full-text PDFs, which are not redistributed because of copyright; the DOIs in `S1_corpus_coded.csv` identify every document.

1. `01_extract_text.sh` – extract text from the PDFs with `pdftotext`.
2. `02_metadata_crossref.py` – match texts to the screening list and retrieve metadata from the Crossref API.
3. `03_candidate_sentences.py` – list candidate sentences that report a temperature value with a cooling verb (494 sentences from 166 studies). Each was then read in context and coded by hand into `S2_cooling_values.csv`; values quoted from other studies, model-error statistics and background climate values were discarded.
4. `04_region_climate_coding.py` – code region and Köppen–Geiger climate from place names, with manual corrections.
5. `05_review_coverage.py` – code topic coverage of earlier reviews by term density per 1,000 words.
6. `06_figures.py` – reproduce the data figures from `data/` (no PDFs needed).

```bash
conda env create -f environment.yml && conda activate uhi-cooling-review
cd code && python 06_figures.py
```

## Notes

- Region, climate and evidence-method codes come from keyword dictionaries with manual correction and are indicative.
- Cooling values mix means and maxima and differ in baseline; they describe the spread of reported effects and are not pooled effect sizes.
- A DOI-versioned archive will be created on acceptance.

## Citation

Islam, M., Ahmed, M.S. Nature-based and engineered solutions for urban heat: a systematic review of cooling performance, trade-offs, costs and real-world implementation. Submitted to *Building and Environment*.
