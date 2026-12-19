#!/usr/bin/env bash
# Download Climate Reanalyzer's daily world sea surface temperature series (NOAA OISST v2.1, 60S-60N) into archive/.
# Use the json_2clim path: the older /json/ path stopped updating in September 2024.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p archive
curl -sSf --retry 3 -A "datahub-research (contact: https://datahub.io)" -o archive/oisst2.1_world2_sst_day.json \
  https://climatereanalyzer.org/clim/sst_daily/json_2clim/oisst2.1_world2_sst_day.json
