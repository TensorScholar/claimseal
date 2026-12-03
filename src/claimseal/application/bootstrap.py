from pathlib import Path

from claimseal.adapters.exporters import ExporterRegistry
from claimseal.adapters.generator import ExtractiveAnswerGenerator
from claimseal.adapters.memory import MemoryStore
from claimseal.adapters.parsers import ParserRegistry
from claimseal.adapters.sqlite import SQLiteStore
from claimseal.application.service import ClaimSealService


def build_service(database: str | Path | None = None) -> ClaimSealService:
    return ClaimSealService(
        store=SQLiteStore(database) if database else MemoryStore(),
        parser=ParserRegistry(),
        exporter=ExporterRegistry(),
        generator=ExtractiveAnswerGenerator(),
    )
