#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
tmp=$(mktemp -d)
cleanup() {
    if [ -f "$tmp/check18" ]; then unlink "$tmp/check18"; fi
    if [ -d "$tmp/graphs" ]; then
        for file in "$tmp"/graphs/*.txt; do
            if [ -f "$file" ]; then unlink "$file"; fi
        done
        rmdir "$tmp/graphs"
    fi
    rmdir "$tmp"
}
trap cleanup EXIT
python3 checks/verify_block.py
python3 checks/check_ope.py
python3 checks/audit.py
python3 checks/circuits.py
python3 checks/check_martin.py --prime-five
python3 thirteen/check13.py
python3 thirteen/check_all.py
python3 checks/permanent.py
g++ -std=c++20 -O3 checks/check18.cpp -o "$tmp/check18"
"$tmp/check18"
python3 checks/appendix.py
python3 checks/crosscheck.py
python3 checks/check107.py --write "$tmp/graphs"
for f in X.txt Y.txt X_completed.txt Y_completed.txt; do
    cmp "graphs107/$f" "$tmp/graphs/$f"
done
echo "All finite checks passed."
