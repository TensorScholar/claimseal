class ClaimSealError(Exception):
    """Base error for expected ClaimSeal failures."""


class UnsafeDocumentError(ClaimSealError):
    """Document failed safety validation."""


class InvalidQuestionnaireError(ClaimSealError):
    """Questionnaire is structurally valid but unusable."""


class UnsupportedFormatError(ClaimSealError):
    """No parser or exporter supports the format."""


class NotFoundError(ClaimSealError):
    """Entity does not exist."""


class InvalidTransitionError(ClaimSealError):
    """Workflow transition is not valid."""


class UnsafeExportError(ClaimSealError):
    """Export destination or payload failed safety validation."""


class IntegrityError(ClaimSealError):
    """Evidence or audit data failed integrity validation."""
