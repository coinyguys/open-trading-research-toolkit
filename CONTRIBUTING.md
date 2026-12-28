# Contributing

Thank you for your interest in contributing to **Open Trading Research Toolkit**!

## Development Setup
```bash
git clone https://github.com/coinyguys/open-trading-research-toolkit.git
cd open-trading-research-toolkit
pip install -e ".[dev]"
pytest
```

## Pull Request Guidelines
- Keep changes focused and well-tested.
- Add unit tests in `tests/` for new features or bug fixes.
- Ensure `pytest` passes before opening a PR.
- No private credentials, API keys, or proprietary trading strategies should be committed.
