<h1 align="center">claimseal</h1>

<p align="center">
  <strong>Evidence-governed RFP and security-questionnaire answers.</strong>
</p>

<p align="center">
  <a href="https://pypi.org/project/claimseal/"><img alt="PyPI" src="https://img.shields.io/pypi/v/claimseal.svg"></a>
  <a href="https://github.com/TensorScholar/claimseal/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/TensorScholar/claimseal/ci.yml.svg?branch=main&amp;label=CI"></a>
  <a href="LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/badge/license-Apache--2.0-64748b"></a>
</p>

A questionnaire answer can cite the wrong product’s policy, retain an approval after its source changes, or ship with no approved evidence at all. ClaimSeal fingerprints the questionnaire and sources, drafts only from retained evidence, binds review to the exact answer and evidence digests, and repeats the checks at export. No approved evidence produces `unanswerable`, not a plausible guess.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/TensorScholar/claimseal/main/docs/assets/architecture-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/TensorScholar/claimseal/main/docs/assets/architecture-light.svg">
    <img alt="ClaimSeal pipeline: fingerprint inputs, retrieve and draft, bind review, then recheck and export" src="https://raw.githubusercontent.com/TensorScholar/claimseal/main/docs/assets/architecture-light.svg" width="820">
  </picture>
</p>

## Run the local demo

```bash
python -m pip install claimseal
NO_COLOR=1 TERM=dumb claimseal demo |
  grep -E '"(evidence_coverage|unanswerable|audit_events)":'
```

```text
    "evidence_coverage": 1.0,
    "unanswerable": 0,
  "audit_events": 10
```

The demo creates a questionnaire, SQLite database, and completed export in a temporary directory. It uses deterministic extractive drafting and automatically records sensitive-answer approvals as `demo-reviewer`. Those are simulated demonstration reviews, not authenticated human approvals. No API key, network call, or LLM is required.

## Where the controls sit

| Capability | Implemented boundary |
| --- | --- |
| Questionnaire import | XLSX, DOCX, CSV, JSON, Markdown, and text-extractable PDF with bounded parsing and source fingerprints |
| Evidence registry | Approval, owner, version, classification, freshness, applicability, and content/provenance identities |
| Retrieval and drafting | Deterministic lexical retrieval and extractive evidence-only answers |
| Claim policy | `answered`, `review_required`, `unanswerable`, `stale`, and `conflict` states |
| Review | Approval, rejection, or edited text bound to the exact answer/evidence digest; edited text must reuse a complete evidence excerpt |
| Export | Rechecks answer state, review binding, evidence validity, and source identity; neutralizes spreadsheet formulas and refuses overwrite |
| Source changes | Impact scanning and identity-preserving revalidation; old reviews remain historical and cannot authorize a new digest |
| Persistence and audit | Single-node SQLite or in-memory storage, transactional state/audit writes, and a hash-linked local audit chain |

Retrieval and claim-shape checks are conservative heuristics, not semantic entailment or proof that a statement is true. Governance metrics describe local workflow state; they do not measure labor savings, answer accuracy, or customer outcomes.

## CLI

| Command | Purpose |
| --- | --- |
| `claimseal demo` | Run the self-contained local demonstration. |
| `claimseal ingest-source` | Ingest one local UTF-8 evidence source into the registry. |
| `claimseal ingest-github-source` | Read one exact GitHub file and pin it to an immutable commit; requires the `github` extra and `CLAIMSEAL_GITHUB_TOKEN`. |
| `claimseal process` | Import a questionnaire, draft answers, and attempt export; unresolved export returns `2`. |
| `claimseal review-answer` | Record a review decision for one answer snapshot. |
| `claimseal export` | Re-run export gates and create the requested output. |
| `claimseal impact-scan` | Report evidence changes that affect existing answers. |
| `claimseal revalidate` | Revalidate impacted answers and require fresh review where needed. |
| `claimseal governance-metrics` | Print metrics derived from current persisted state. |
| `claimseal verify-audit` | Verify the local audit chain. |
| `claimseal serve` | Start the optional evaluation API; install the `web` extra. |
| `claimseal --version` | Print the installed version. |

Use `claimseal COMMAND --help` for required arguments and options.

## Format behavior

| Input | Output behavior |
| --- | --- |
| XLSX | Writes to exact writable worksheet targets and neutralizes formula-like cells. |
| DOCX | Appends answers at recorded paragraph or table locations. |
| CSV | Writes adjacent answer cells with formula neutralization. |
| JSON | Emits a JSON claim ledger. |
| Markdown | Emits a JSON claim ledger rather than modifying the source. |
| PDF | Accepts text-extractable input and emits a JSON claim ledger. |

No OCR or macro-enabled Office support is included. PDF parsing is bounded but is not a malware sandbox.

## Scope and evidence

`0.1.0rc2` is a release candidate for local evaluation and external review, not deployment as an unauthenticated hosted service. Reviewer names are caller-supplied labels. The audit chain is local and hash-linked, not externally anchored proof. SQLite and exported files do not share a distributed transaction. The optional API does not supply production authentication, authorization, tenancy, rate limiting, or DLP.

The optional GitHub connector reads one exact file at a pinned commit; it does not search repositories or write to them. Its checked-in smoke evidence does not establish arbitrary organization credentials, SSO, proxies, or production reachability. Synthetic adversarial results remain regression evidence, not customer accuracy or production-safety measurements.

See [limitations](docs/limitations.md), the [security model](docs/security-model.md), and [format support](docs/formats.md) before integrating beyond the local workflow.

## Documentation

[Architecture](docs/architecture.md) · [Compatibility](docs/compatibility.md) · [Revalidation and metrics](docs/revalidation-and-metrics.md) · [GitHub connector](docs/integrations/github.md) · [Release validation](docs/audits/0.1.0rc2.md)

Part of the [TensorScholar](https://github.com/TensorScholar) deterministic governance stack. Licensed under [Apache-2.0](LICENSE).
