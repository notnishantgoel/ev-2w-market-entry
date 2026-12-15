#!/usr/bin/env bash
# Re-downloads the government PDFs used to build data/raw/population_* and data/raw/state_ev_policy_*.
# They are not committed (licence unclear). Files go to data/raw/downloads/ (git-ignored).
# Sizes as of 15 Dec 2026. VAHAN and PIB data were read from web pages, see README "Reproducing the data".
set -euo pipefail
cd "$(dirname "$0")/../data/raw" && mkdir -p downloads && cd downloads
get() { echo "-> $1"; curl -fsSL --max-time 180 -A "Mozilla/5.0" -o "$1" "$2"; }
get population_projections_2011_2036_nhm.pdf "https://nhm.gov.in/New_Updates_2018/Report_Population_Projection_2019.pdf"          # ~11.5 MB, Table 11
get mp_ev_policy_2025.pdf                    "https://invest.mp.gov.in/wp-content/uploads/2025/02/MP-EV-Policy-2025_FINAL-1.pdf"    # ~1.4 MB, s.11.1
get up_ev_policy_2022.pdf                    "https://invest.up.gov.in/wp-content/uploads/2022/10/evs_171022.pdf"                    # ~90 KB (news reprint)
get telangana_go_ev_tax_exemption.pdf        "https://www.transport.telangana.gov.in/pdf_uploads/GO%20MS%20No%20121612273174.pdf"    # ~0.6 MB, G.O.Ms.No.12
get odisha_ev_policy_2021.pdf                "https://greenenergyinvest.odisha.gov.in/wp-content/uploads/2023/07/odisha-electrical-vehicle-policy-2021.pdf"  # ~4.8 MB
get bee_andhra_pradesh_ev_policy.pdf         "https://beeindia.gov.in/sites/default/files/Andhra%20Pradesh.pdf"                      # ~0.35 MB, G.O.MS.No.74 (2018)
ls -la
