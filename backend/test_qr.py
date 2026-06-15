from services.qr_service import generate_qr_code
import uuid

athlete_id = str(uuid.uuid4())
qr_token = str(uuid.uuid4())

path = generate_qr_code(qr_token, athlete_id)
print("QR saved at:", path)
print("Token encoded:", qr_token)