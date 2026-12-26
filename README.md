<p align="center">
  <img src="img/whippet-crypt-banner.png" width="800" alt="encryption study banner">
</p>

# Vigenère Cipher Utilities

![Version](https://img.shields.io/badge/version-2.0.0-blue)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

An educational classical cryptography toolkit originally developed in 2020 and modernized in 2026. Demonstrates polyalphabetic substitution, modular arithmetic and statistical cryptanalysis. **Do not use Vigenère to protect sensitive information.**

## Quick Start

Python 3.10+ is required; no third-party runtime dependencies.

```bash
python cli.py --help
python vigenere_demo.py
python cli.py encrypt --text "ATTACK AT DAWN" --key LEMON
python cli.py decrypt --text "LXFOPV EF RNHR" --key LEMON
```

Expected encryption: `LXFOPV EF RNHR`.

## Commands

| Command | Purpose | Options |
|---|---|---|
| `encrypt` | Encrypt text | `--key`, `--legacy`, `--preserve-case` |
| `decrypt` | Decrypt text | `--key`, `--legacy`, `--preserve-case` |
| `crack` | Estimate a known-length key using English letter frequencies | `--period`, `--legacy` |
| `analyze` | Mean column index of coincidence and standard-mode Kasiski factor counts | `--maximum`, `--legacy` |
| `frequency` | Text-based letter frequency chart | — |
| `square` | Display the Vigenère square | — |

All commands except `square` require exactly one of `--text` or `--input FILE`. All accept `--output FILE` to write UTF-8 output instead of printing. Existing output files are not overwritten.

```bash
python cli.py encrypt --input plaintext.txt --key LEMON --output ciphertext.txt
python cli.py analyze --input ciphertext.txt --maximum 12
python cli.py crack --input ciphertext.txt --period 5
python cli.py frequency --text "HELLO WORLD"
python cli.py square
```

## Alignment and Compatibility

| Mode | Key advances on | Default |
|---|---|---|
| Standard | ASCII letters only | Yes |
| Legacy | Every character position | No |

Use `--legacy` for ciphertext produced by the original 2020 implementation. ASCII letters are uppercased unless `--preserve-case` is supplied; other characters are copied unchanged. The legacy mode reproduces original ASCII alignment, not the original Unicode uppercasing behavior.

## Python API

```python
from vigenere import vigenere, Method
cipher = vigenere("Hello World", "KEY", Method.ENCRYPT)
plain = vigenere(cipher, "KEY", Method.DECRYPT)
```

`Method.CRACK` now returns an estimated key; pass `key_length` to select its length (default 3 for API compatibility). Frequency analysis is heuristic, assumes English, and can fail on short or atypical texts. IC and Kasiski results suggest periods, not proof of a key length. Kasiski uses standard letter-only alignment.

## Project Structure

| File | Responsibility |
|---|---|
| `vigenere.py` | Core cipher and compatibility API |
| `freqAnalysis.py` | Letter counts, frequency scores and IC |
| `cryptanalysis.py` | Known-period key estimates and period analysis |
| `cli.py` | Command-line interface |
| `vigenere_demo.py` | Original educational demonstrations, corrected |
| `tests/` | Automated regression tests |
| `pyproject.toml` | Packaging metadata |

## Testing and Installation

```bash
python -m pip install -e '.[test]'
python -m pytest
vigenere-cli --version
```

## Version History

- **2.0.0 (2026):** Corrected alignment and key estimation, input validation, legacy mode, CLI, statistical demonstrations, text visualizations, tests and packaging.
- **1.0 (2020):** Original educational cipher implementation.

## License

MIT — Copyright © 2020 Bernard Avenatti. See `LICENSE` and `THIRD_PARTY_LICENSES.md`.
