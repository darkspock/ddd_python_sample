class ClientNotFoundException(Exception):
    """Raised when a client cannot be found by ID."""

    def __init__(self, client_id: str):
        self.client_id = client_id
        super().__init__(f"Client with id '{client_id}' not found")
