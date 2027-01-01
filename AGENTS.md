# celeronova-ai-support — Core Agent Rules

- **Plan First:** Before editing files for any multi-file task, output a concise bullet plan (max 10 lines) listing exact target files and wait for `GO`.
- **Token Hygiene:** Edit only relevant files with minimal diffs. Never reprint unchanged code blocks or write long summaries.
- **No Data Bloat:** Never generate large hardcoded lists of devices, specs, or error codes. Use at most 2 mock fixtures per category (`verified_fixtures.py`) for tests.
- **Zero Spec Hallucination:** Hardware specs (voltages, pinouts, torque, battery part numbers) must come from verified adapters (`spec_adapters.py`) or return an unverified OEM-lookup fallback.
