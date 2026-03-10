# Telecom KPI Analytics Pipeline

A Python-based data processing pipeline for analyzing 
telecom network KPIs including Voice, VoLTE, VoWiFi, 
4G UU, OnNet/OffNet, and Roaming metrics.

## Overview
This pipeline processes daily telecom KPI data across 
multiple circles and brands, computes key performance 
indicators, and outputs structured CSV reports for 
BI dashboard consumption.

## Scripts

### voice_kpi_processor.py
Processes voice and VoLTE KPIs from outroam, inroam, 
offnet, and onnet datasets. Computes:
- Total MOU Daily (Mn)
- VoLTE MOU / UU Daily (Mn)
- %CS Min Daily (Home, Roam, IC, OG, INROAM)
- VoWiFi MOU / UU Daily (Mn)
- OnNet / OffNet Daily (%)
- 4G UU (Mn)
- Daily 4G Data Volume (PB)

### uu_4g_kpi_processor.py
Processes unique user data across all technologies. 
Computes:
- Daily Unique Users - ALL (Mn)
- 4G UU including Data and VoLTE (Mn)

## KPIs Computed
| KPI | Description |
|-----|-------------|
| Total MOU Daily | Total Minutes of Use per day |
| VoLTE UU Daily | VoLTE Unique Users per day |
| %CS Min Daily | Circuit Switch Minutes % |
| OnNet / OffNet % | On-network vs Off-network traffic |
| 4G UU (Mn) | 4G Unique Users in Millions |
| VoWiFi Min Daily | Voice over WiFi Minutes |

## Setup
```bash
pip install -r requirements.txt
```

Set environment variables:
```bash
export DATA_DIR=data/input/
export OUTPUT_DIR=data/output/
```

## Usage
```bash
python voice_kpi_processor.py
python uu_4g_kpi_processor.py
```

## Output
Structured CSV with columns:
`CAT | CIRCLE_CODE | EVENT_START_DATE | QUAD | VALUE | KPI`

Sorted by KPI → Date → Category for direct BI dashboard ingestion.

## Tech Stack
- Python, Pandas, NumPy
- Telecom Domain: VoLTE, VoWiFi, 4G UU, MOU, OnNet/OffNet