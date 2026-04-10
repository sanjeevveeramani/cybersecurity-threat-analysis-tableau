# The Evolution of Global Cybersecurity Threats (2015–2024)

**Author:** Sanjeev Veeramani  
**Course:** Data Management 1 — Group Project & Course Exam 2025

A data analytics project that examines a decade of global cybersecurity incidents across 10 countries and 7 industries. The project follows a complete data pipeline — from raw data sourcing through cleaning, transformation, enrichment, and visualization — using **Tableau Prep Builder**, **TabPy**, **Python**, and **Tableau Desktop**.

---

## Purpose

Cyberattacks are growing in scale, complexity, and financial impact every year. Organizations across banking, healthcare, government, and IT face threats ranging from phishing and ransomware to nation-state operations and insider attacks. Despite this, many cybersecurity decisions are still made without structured, data-backed analysis.

This project was built to address that gap. Using a 10-year dataset of cybersecurity incidents (2015–2024), the goal was to:

- Quantify the **financial damage** of cyberattacks across industries and countries.
- Measure how quickly incidents are resolved and whether **resolution times** have improved over the years.
- Identify which **attack types, sources, and vulnerabilities** are most prevalent.
- Classify countries and industries by **threat level** based on the number of affected users.
- Build a **repeatable, automated data pipeline** using Tableau Prep and Python that can be extended as new data becomes available.

---

## Dataset

**Source:** [Kaggle – Global Cybersecurity Threats (2015–2024)](https://www.kaggle.com/)

The dataset contains **3,000 records** of cybersecurity incidents spanning 10 years. Each record captures the details of a single incident — where it happened, what type of attack it was, which industry was targeted, how much financial damage it caused, how many users were affected, and how long it took to resolve.

**Columns (14 fields):**

| Field | Description |
|-------|-------------|
| Country Name | Country where the incident occurred |
| Year | Year of the incident (2015–2024) |
| Attack Type | Category of attack — DDoS, Malware, Man-in-the-Middle, Phishing, Ransomware, SQL Injection |
| Target Industry | Sector targeted — Banking, Education, Government, Healthcare, IT, Retail, Telecommunications |
| Financial Loss (in Million $) | Estimated financial damage (raw decimal value) |
| Financial Losses (in millions $) | Rounded financial loss (cleaned integer) |
| Number of Affected Users | Count of users impacted |
| Attack Source | Origin of the attack — Hacker Group, Insider, Nation-state, Unknown |
| Security Vulnerability Type | Vulnerability exploited — Social Engineering, Unpatched Software, Weak Passwords, Zero-day |
| Defense Mechanism Used | Defense in place — AI-based Detection, Antivirus, Encryption, Firewall, VPN |
| Incident Resolution Time (in Hours) | Time taken to resolve the incident |
| Threat Level | Severity classification — High, Medium, Low |
| Is Duplicate Row? | Flag for duplicate detection during cleaning |
| Country | Standardized country name (cleaned from Country Name) |

**Coverage:** 10 countries (Australia, Brazil, China, France, Germany, India, Japan, Russia, United Kingdom, United States of America) across all 10 years.

---

## Project Architecture

The project follows a four-stage pipeline:

```
Raw CSV Data
    │
    ▼
┌─────────────────────────────────┐
│  STAGE 1: Data Cleaning         │
│  (Tableau Prep Builder)         │
│  - Deduplication                │
│  - Column renaming              │
│  - Type standardization         │
│  - Whitespace stripping         │
│  - Financial loss rounding      │
└──────────────┬──────────────────┘
               │
               ▼
┌─────────────────────────────────┐
│  STAGE 2: Data Enrichment       │
│  (TabPy + Python Scripts)       │
│  - Resolution_by_year column    │
│  - Resolution_Category column   │
└──────────────┬──────────────────┘
               │
               ▼
┌─────────────────────────────────┐
│  STAGE 3: Analysis              │
│  (Tableau Desktop)              │
│  - Pivot tables                 │
│  - Calculated fields            │
│  - Aggregations                 │
│  - Dashboards & charts          │
└──────────────┬──────────────────┘
               │
               ▼
┌─────────────────────────────────┐
│  STAGE 4: Presentation          │
│  (PowerPoint)                   │
│  - Findings & visualizations    │
│  - Summary & conclusions        │
└─────────────────────────────────┘
```

---

## Detailed Methodology

### Stage 1 — Data Cleaning (Tableau Prep Builder)

The raw Kaggle dataset had several quality issues that needed to be resolved before any analysis could take place. A Tableau Prep flow (`final_flow.tfl`) was built to handle all cleaning steps in an automated, reproducible pipeline.

**Issues identified and resolved:**

1. **Inconsistent column naming** — The original column headers used inconsistent naming. For example, "Source" was renamed to "Attack Source" and "Vulnerability Typ" was corrected to "Security Vulnerability Type" for clarity and consistency.

2. **Duplicate rows** — Duplicates existed from earlier data augmentation. A deduplication step was applied and a flag column (`Is Duplicate Row?`) was added to track which rows were identified as duplicates before removal.

3. **Leading/trailing whitespace** — Country names and categorical fields had extra spaces (e.g., `" Country"` instead of `"Country"`). All text columns were stripped of whitespace to ensure accurate grouping and filtering.

4. **Inconsistent country naming** — Some records used variations of the same country name. These were standardized into a clean `Country` column to enable reliable geographic analysis.

5. **Financial loss formatting** — The raw `Financial Loss (in Million $)` column contained decimal values. A rounded version (`Financial Losses (in millions $)`) was created as whole numbers for cleaner reporting.

6. **Spelling errors in cells** — Specific cell-level typos were found and corrected, including in the `Attack Type` column.

### Stage 2 — Data Enrichment (TabPy + Python)

After cleaning, two Python scripts were integrated into the Tableau Prep flow using **TabPy** (Tableau's Python server). TabPy allows Python code to run as a step inside a Tableau Prep flow, meaning the enrichment happens automatically every time the flow is executed — no manual intervention needed.

**Script 1: `Tab_presentation1.py` — Year-over-Year Resolution Time**

This script calculates the **average incident resolution time per year** for a specific country (India) and merges it back into the full dataset as a new column called `Resolution_by_year`.

How it works:
- Filters the dataset to rows where `Country Name` equals "India."
- Groups by `Year` and computes the mean of `Incident Resolution Time (in Hours)`.
- Performs a left join back onto the original dataset on `Year`, so every row gets the corresponding yearly average.
- Rounds the result to a whole number for readability.

This enables trend analysis — you can see at a glance whether India's average resolution time is improving or worsening year over year, and compare individual incidents against the country's yearly average.

**Script 2: `tabpy_ppt2.py` — Resolution Time Categories**

This script adds a categorical classification of resolution time as a new column called `Resolution_Category`.

The logic:
- **Short** — Resolution time ≤ 18 hours
- **Medium** — Resolution time between 19 and 24 hours
- **Long** — Resolution time > 24 hours

This transformation converts a continuous numeric field into a discrete category, making it possible to create bar charts, pie charts, and cross-tabulations that show the distribution of fast vs. slow incident responses across countries, industries, and attack types.

### Stage 3 — Analysis & Visualization (Tableau Desktop)

With the cleaned and enriched dataset, analysis was performed in Tableau Desktop using a combination of calculated fields, pivot tables, aggregations, and visualizations.

**Analyses performed:**

- **Financial losses by industry** — A pivot table was created to compare total and average financial losses across all 7 industries. Banking emerged as the most financially impacted sector.

- **Affected users by country and industry** — Calculated fields identified which country-industry combinations had the highest and lowest user impact. France's Education sector had the fewest affected users, while Russia's IT industry had the most.

- **Threat level classification** — A custom function was built to classify threat levels into High, Medium, and Low based on the number of affected users. This revealed that the United States has a High Threat Level specifically in the government sector, driven by nation-state attacks.

- **Country-level aggregation** — Countries were sorted by aggregated values including total financial loss, count of attack types, and number of affected users, providing a ranked view of cybersecurity risk by nation.

- **Resolution time trends** — Line charts tracked average resolution times over the 2015–2024 period, broken down by country, showing whether response capabilities are improving.

- **Attack source vs. target industry** — Cross-tabulations revealed that the IT sector faces the highest volume of incidents, with "Unknown" attack sources accounting for the largest share of affected users.

### Stage 4 — Presentation

All findings, visualizations, and conclusions were compiled into a PowerPoint presentation (`The_Evolution_of_Global_Cybersecurity_Threats.pptx`) covering the dataset introduction, data quality issues, cleaning methodology, Tableau Prep flow screenshots, key visualizations, and a summary of conclusions.

---

## Key Findings

- **Banking** is the most financially impacted industry across all countries studied.
- **Brazil** has the highest average number of affected users per incident (~544,539).
- **Germany** shows the highest average financial loss per incident (~$54 million).
- **IT sector** experiences the highest total count of cybersecurity incidents, with "Unknown" attack sources dominating the affected user counts.
- **Phishing attacks in the UK** exhibit the longest average incident resolution times.
- The **United States** was classified as having a **High Threat Level** in the government sector, specifically driven by nation-state attacks.
- The **Education sector in France** recorded the lowest number of affected users across all country-industry combinations.

---

## Repository Structure

```
cybersecurity-threats-analysis/
│
├── README.md                          # Project documentation
├── .gitignore                         # Git ignore rules
│
├── data/
│   └── Final_Dataset2.csv             # Cleaned dataset (3,000 records, 14 columns)
│
├── tableau/
│   └── final_flow.tfl                 # Tableau Prep flow (full data pipeline)
│
├── scripts/
│   ├── Tab_presentation1.py           # TabPy script — resolution time by year
│   └── tabpy_ppt2.py                  # TabPy script — resolution time categories
│
└── presentation/
    └── The_Evolution_of_Global_Cybersecurity_Threats.pptx   # Final presentation
```

---

## Tools & Technologies

| Tool | Version / Detail | Role in Project |
|------|-----------------|-----------------|
| **Tableau Prep Builder** | — | Data cleaning, deduplication, joins, flow orchestration |
| **TabPy** | Tableau Python Server | Executing Python scripts inside Tableau Prep flows |
| **Python** | pandas library | Custom data transformation and enrichment logic |
| **Tableau Desktop** | — | Visualization, dashboards, calculated fields, pivot tables |
| **PowerPoint** | — | Final presentation of findings and methodology |
