from services.supabase_service import insert_athlete, get_athlete_by_token
import uuid

test_token = str(uuid.uuid4())

athlete = insert_athlete({
    "user_name": "Test Athlete",
    "dob": "2002-01-01",
    "gender": "Male",
    "sport": "Athletics",
    "team_club": "Test Club",
    "height": 175,
    "weight": 70
}, test_token)

print("Inserted:", athlete)

fetched = get_athlete_by_token(test_token)
print("Fetched back:", fetched)