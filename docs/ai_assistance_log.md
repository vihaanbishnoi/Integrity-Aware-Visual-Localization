# AI assistance audit log

Record actual assistance and observed corrections throughout development. Do not manufacture failures to satisfy the submission rubric.

## Repository foundation

- Tool: OpenAI Codex desktop assistant. Exact model identifier is not exposed in this session.
- Assistance: recovered project context, inspected assignment requirements, scaffolded the repository, implemented a provisional sample loader/runner, and added execution checks and documentation.
- Observed incorrect assumption: the assistant initially tried PDF extraction with `pypdf` in the system Python without checking whether it was installed. This failed with `ModuleNotFoundError`.
- Diagnosis and correction: located the bundled workspace Python runtime, which includes `pypdf`. A subsequent output encoding failure was corrected by enabling Python UTF-8 mode. The assignment was then successfully read.
- Impact: tooling setup failure only; no product behavior or benchmark was fabricated. Record product-logic mistakes here if encountered during later modules.
- Deadline clarification: the user explicitly corrected the submission deadline to December 6, 2026, 2:00 PM IST; this supersedes the earlier discussion's 5 PM assumption.

Validation results are recorded in the implementation commits and benchmark output. This log must be updated as implementation proceeds.

### Module 0 validation

- `python -m src.main`: completed and emitted `NOT_EVALUATED` for the sample.
- `python -m pytest`: 12 tests passed on Python 3.13.5.
- `python benchmarks/benchmark.py`: completed 1,000 iterations; measured scaffold latency is recorded in `benchmarks/results.json`.
- `SUBMISSION.md`: 386 whitespace-delimited words.
- Docker CLI is installed, but the Docker engine is unavailable (`dockerDesktopLinuxEngine` pipe missing). Container build/run validation remains pending.
