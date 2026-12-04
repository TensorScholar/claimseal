<h1 align="center">claimseal</h1>

<p align="center">
  <strong>Evidence-locked RFP and security-questionnaire answers, verified again at export.</strong>
</p>

<p align="center">
  <a href="https://pypi.org/project/claimseal/"><img alt="PyPI" src="https://img.shields.io/pypi/v/claimseal.svg"></a>
  <a href="https://github.com/TensorScholar/claimseal/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/TensorScholar/claimseal/ci.yml.svg?branch=main&amp;label=CI"></a>
  <a href="LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/badge/license-Apache--2.0-64748b"></a>
</p>

Every 200-row buyer security spreadsheet hides the same three bugs: an answer pulled from the wrong product tier, a sign-off carried over after last month's policy update, or a confident "Yes" written with no backing doc at all.

### Why not RAG or an LLM over our wiki?

Standard RAG paraphrases policy text, mixes tiers, invents plausible answers when evidence is absent, and forgets when a source document changes next month. **ClaimSeal** drafts strictly from verbatim approved excerpts (emitting `unanswerable` on gaps), binds human review to exact answer and source hashes, and re-verifies every check at export.

## Quickstart

Runs locally from PyPI with no repo clone, API key, LLM, or network call:

```bash
python -m pip install claimseal
claimseal demo --directory ./demo-run
claimseal verify-audit ./demo-run/claimseal.db
```

```text
{
  "questionnaire": {
    "questions": [
      { "id": "q1", "text": "Do you encrypt customer data at rest?", "sensitivity": "security", ... },
      { "id": "q2", "text": "Do you provide legal indemnity?", "sensitivity": "legal", ... },
      { "id": "q3", "text": "What is your favorite color?", "sensitivity": "standard", ... }
    ], ...
  },
  "answers": [
    {
      "question_id": "q1",
      "text": "Customer data is encrypted at rest using AES-256 and in transit using TLS 1.3.",
      "status": "review_required",
      "evidence": [{ "source_uri": "policy://security/encryption", "source_digest": "6aa097...", ... }],
      "reasons": ["sensitive_question"]
    }, ...
  ],
  "metrics": { "answers": 3, "auto_answer_rate": 0.3333..., "review_rate": 0.6666..., "evidence_coverage": 1.0, "unanswerable_rate": 0.0 },
  "export": { "format": "json", "answered": 1, "review_required": 2, "unanswerable": 0, ... },
  "output": "demo-run/completed.json",
  "audit_events": 10
}
audit chain valid
```

The demo imports a sample questionnaire into `./demo-run/claimseal.db`, drafts extractive answers, records simulated approvals as `demo-reviewer`, writes `demo-run/completed.json`, and verifies the hash-linked audit chain (exit `0`).

## From spreadsheet to sealed export

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/TensorScholar/claimseal/main/docs/assets/architecture-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/TensorScholar/claimseal/main/docs/assets/architecture-light.svg">
    <img alt="ClaimSeal pipeline: fingerprint inputs, retrieve and draft, bind review, then recheck and export" src="https://raw.githubusercontent.com/TensorScholar/claimseal/main/docs/assets/architecture-light.svg" width="820">
  </picture>
</p>

- **Fingerprint inputs & sources:** Hashes imported questionnaires and tracks each approved source by owner, version, classification, freshness, and product/region applicability.
- **Excerpt-only drafting:** Deterministic lexical retrieval assigns explicit states (`answered`, `review_required`, `unanswerable`, `stale`, `conflict`). Missing evidence returns `unanswerable`.
- **Digest-bound review & revalidation:** Approvals, rejections, and excerpt-backed edits lock to exact answer and evidence digests. When a source changes, `impact-scan` and `revalidate` flag impacted rows—old approvals never carry onto a new digest.
- **Export gates & audit:** Export rechecks state, review binding, freshness, and source identity, neutralizes spreadsheet formulas, refuses overwrite, and logs transactions to a hash-linked local SQLite audit chain.

## Format support

| Input | Export behavior |
| --- | --- |
| XLSX / CSV | Writes to exact target cells and neutralizes formula-like strings. |
| DOCX | Appends answers at recorded paragraph or table locations. |
| JSON / Markdown / text PDF | Emits a JSON claim ledger without modifying the source file. |

OCR and macro-enabled Office files are not supported.

## CLI

| Command | Purpose |
| --- | --- |
| `claimseal demo` | Run the offline demonstration (`--directory` to persist files). |
| `claimseal ingest-source` | Register one local UTF-8 evidence source. |
| `claimseal ingest-github-source` | Pin one exact GitHub file at an immutable commit (`github` extra + `CLAIMSEAL_GITHUB_TOKEN`). |
| `claimseal process` | Import, draft, and attempt export (unresolved export exits `2`). |
| `claimseal review-answer` | Record an approval, rejection, or excerpt-backed edit for an answer snapshot. |
| `claimseal export` | Re-run export gates and write the output artifact. |
| `claimseal impact-scan` / `revalidate` | Find answers impacted by changed sources and require fresh review. |
| `claimseal governance-metrics` / `verify-audit` | Print persisted workflow metrics or verify the SQLite hash chain. |
| `claimseal serve` | Start the optional local evaluation API (`web` extra). |

Run `claimseal COMMAND --help` for arguments and flags.

## Documentation

[Architecture](docs/architecture.md) · [Format support](docs/formats.md) · [Revalidation and metrics](docs/revalidation-and-metrics.md) · [GitHub connector](docs/integrations/github.md) · [Security model](docs/security-model.md) · [Limitations](docs/limitations.md) · [Release validation](docs/audits/0.1.0rc2.md)

## Current Scope

`0.1.0rc2` is a release candidate for local evaluation, not an unauthenticated hosted service. Reviewer names are caller-supplied labels, the hash-linked audit chain is local (not externally anchored), SQLite and exported files do not share a distributed transaction, and the optional `serve` API omits production auth, tenancy, rate limiting, and DLP.

Lexical retrieval and claim checks are conservative heuristics rather than semantic entailment proofs, PDF parsing is bounded rather than a malware sandbox, and the optional GitHub connector reads one pinned commit of a single file. See [limitations](docs/limitations.md) and the [security model](docs/security-model.md).

Part of the [TensorScholar](https://github.com/TensorScholar) stack. Licensed under [Apache-2.0](LICENSE).
