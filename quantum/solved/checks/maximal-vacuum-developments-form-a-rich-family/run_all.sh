#!/bin/sh
# Runs every check in sequence (Python 3 + sympy; about ten seconds in total on a laptop).
# Each script prints PASS as its last line only if all of its assertions hold.
cd "$(dirname "$0")" || exit 1
status=0
for f in check_vacuum check_kretschmann check_invariant_gradients check_electric_weyl check_killing_isometry check_profile; do
  r=$(PYTHONDONTWRITEBYTECODE=1 python3 "$f.py" 2>&1 | tail -n 1)
  echo "$f: $r"
  [ "$r" = "PASS" ] || status=1
done
exit $status
