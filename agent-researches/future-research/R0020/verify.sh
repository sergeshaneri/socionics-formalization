set -eu
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
sha256sum -c SHA256SUMS
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 -B calculate.py "$tmp"
cmp results/data.json "$tmp"
python3 -B test.py "$tmp"
