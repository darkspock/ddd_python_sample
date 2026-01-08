class InvalidPartySizeException(Exception):
    """Raised when party size validation fails."""

    def __init__(self, message: str):
        super().__init__(message)
