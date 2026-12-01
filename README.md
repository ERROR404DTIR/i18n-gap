# i18n-gap

<p align="center"><img src="assets/banner.svg" width="100%" alt="i18n-gap animated workflow"></p>

**Find translation drift across language catalogs before shipping a multilingual release.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-16A34A) ![License](https://img.shields.io/badge/License-MIT-8B5CF6)

## Features
- Flattens nested JSON objects into stable dotted keys.
- Reports missing and unexpected keys for each locale.
- Supports JSON output for CI pipelines and a non-zero exit code when gaps exist.

## Run
Python 3.10+.

```bash
python3 main.py --help
python3 main.py en.json fa.json de.json
python3 main.py en.json fa.json --json report.json
```

## Verify
```bash
python3 main.py --self-test
```

The self-test uses synthetic inputs and does not modify personal files.

## Project layout
- `main.py` — application and built-in self-test.
- `assets/banner.svg` — animated workflow graphic.
- `LICENSE` — MIT License.

## Contributing
Open an issue with a small reproducible example. Keep pull requests focused and run the self-test before submitting.

## License
MIT. See [LICENSE](LICENSE).

---
More open-source work: [error404dt.ir](https://error404dt.ir).
