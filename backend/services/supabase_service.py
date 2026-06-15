import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.environ["SUPABASE_URL"]
SUPABASE_SERVICE_KEY = os.environ["SUPABASE_SERVICE_KEY"]

supabase: Client = create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY)

def insert_athlete(athlete_data: dict, qr_token: str) -> dict:
    payload = {**athlete_data, "qr_token": qr_token}
    result = supabase.table("user_profiles").insert(payload).execute()
    return result.data[0]

def get_athlete_by_token(token: str) -> dict | None:
    result = supabase.table("user_profiles").select("*").eq("qr_token", token).execute()
    if not result.data:
        return None
    return result.data[0]