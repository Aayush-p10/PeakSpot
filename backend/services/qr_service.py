import os
import qrcode
from dotenv import load_dotenv

load_dotenv()

QR_OUTPUT_DIR = os.environ.get("QR_OUTPUT_DIR", "./generated_qr")

def generate_qr_code(qr_token: str, athlete_id: str) -> str:
    """
    Generates a QR code PNG encoding only the qr_token.
    Saves it as {athlete_id}.png in QR_OUTPUT_DIR.
    Returns the file path.
    """
    os.makedirs(QR_OUTPUT_DIR, exist_ok=True)

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )
    qr.add_data(qr_token)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")

    file_path = os.path.join(QR_OUTPUT_DIR, f"{athlete_id}.png")
    img.save(file_path)

    return file_path