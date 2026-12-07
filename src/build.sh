#!/bin/sh
# Rebuild every generated page into ../site and ../design-board.
# The homepage (site/index.html, design-board/Main.dc.html) is edited by hand.
cd "$(dirname "$0")"
python3 build_exchange3.py 7700
python3 build_shares.py 6900
python3 build_ledger.py 4400
python3 build_registry.py 4300
python3 build_solutions.py 5000 3900 3500 4250 2300
python3 build_spotlight.py 5200
python3 build_pricing.py 3900
python3 build_about.py 3000
python3 build_faq.py 4700
python3 build_forms.py
