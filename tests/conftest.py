from datetime import UTC, datetime

import pytest

from claimseal.adapters.exporters import ExporterRegistry
from claimseal.adapters.generator import ExtractiveAnswerGenerator
from claimseal.adapters.memory import MemoryStore
from claimseal.adapters.parsers import ParserRegistry
from claimseal.application.service import ClaimSealService
from claimseal.domain.models import SourceDocument


@pytest.fixture
def service() -> ClaimSealService:
    service = ClaimSealService(
        store=MemoryStore(),
        parser=ParserRegistry(),
        exporter=ExporterRegistry(),
        generator=ExtractiveAnswerGenerator(),
    )
    service.ingest_source(
        SourceDocument(
            id="security",
            title="Security standard",
            owner="security",
            version="1",
            content="Customer data is encrypted at rest with AES-256 and in transit with TLS 1.3.",
            source_uri="policy://security",
            updated_at=datetime.now(UTC),
            tags=frozenset({"encryption", "customer", "data", "rest", "transit"}),
        )
    )
    service.ingest_source(
        SourceDocument(
            id="legal",
            title="Legal policy",
            owner="legal",
            version="1",
            content=(
                "Indemnity terms require legal review and are defined in the governing contract."
            ),
            source_uri="policy://legal",
            updated_at=datetime.now(UTC),
            tags=frozenset({"indemnity", "legal", "contract"}),
        )
    )
    return service
