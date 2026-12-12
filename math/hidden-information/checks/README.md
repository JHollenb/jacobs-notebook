# Arithmetic checks

From this directory, run the Chebyshev-mirror mechanics check and the signed-exponent check. The latter imports the acquisition-distribution check and uses SymPy.

```sh
python3 -m pip install -r requirements.txt
python3 chebyshev_mirror_check.py
python3 signed_exponent_check.py
```

The full monograph suite lives in the original research checkout at `research/papers/hidden-information-109/code/`.
