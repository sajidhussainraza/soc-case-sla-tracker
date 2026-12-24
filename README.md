<p align="center">
  <img src="assets/logo.png" alt="Cyber Legends official logo" width="220">
</p>

<h1 align="center">SOC Case SLA Tracker</h1>

<p align="center">Track SOC case response and resolution SLAs by priority, with breach lists and mean time to resolve.</p>

<p align="center"><strong>Cyber Legends, Lahore</strong> | Imagin The Possibility | <a href="https://cyberlegends.org">cyberlegends.org</a></p>

![Example output overview](assets/overview.svg)

## Why this exists

SOC value is proven with SLA numbers. This tool computes response and resolution compliance per priority from case timestamps and names every breached case.

## Features

- Response and resolution SLA targets per priority
- Breach lists for response and resolution separately
- Mean time to respond and resolve by priority
- Open case ageing against a reference time
- Pure Python standard library, no network calls, no data leaves your machine
- Library API (`analyze`) plus a command line interface
- Bundled sample data and a runnable example

## Mapping

SOC operations metrics; complements ISO/IEC 27001 A.5.24-A.5.26 incident management evidence.

## Install

```bash
git clone <this-repository>
cd soc-case-sla-tracker
pip install -e .
```

Python 3.9 or newer. No third party dependencies.

## Usage

```bash
PYTHONPATH=src python -m soc_case_sla examples/sample.json
# or, after install:
soc-case-sla-tracker examples/sample.json --output results.json
# or run the bundled example:
python examples/run_example.py
```

Library use:

```python
import json
from soc_case_sla import analyze

data = json.load(open("examples/sample.json"))
print(analyze(data))
```

## Input format

`{"reference_time": "2026-12-24T12:00:00", "cases": [{"id": "C-1", "priority": "P1", "created": "2026-12-24T08:00:00", "first_response": "2026-12-24T08:20:00", "resolved": "2026-12-24T11:00:00"}]}`. Default SLA minutes response/resolution: P1 30/240, P2 60/480, P3 240/1440, P4 480/4320.

See `examples/sample.json` for a complete worked example.

## Output

JSON with compliance percentages, breaches, MTTR/MTTResolve by priority and per-case detail.

## Tests

```bash
python -m unittest discover -s tests -v
# or, if pytest is installed:
python -m pytest
```

## Security

See [SECURITY.md](SECURITY.md). Report vulnerabilities privately to
info@cyberlegends.org.

## License

MIT. See [LICENSE](LICENSE).

## About Cyber Legends

Built by Cyber Legends, Lahore, a cybersecurity training, services and
solutions provider. Explore trainings and services at
[cyberlegends.org](https://cyberlegends.org). #CyberLegends
