import uuid

def generate_token() -> str:
    """
    Generates a cryptographically random unique token
    to be encoded into the QR code.
    """
    return str(uuid.uuid4())