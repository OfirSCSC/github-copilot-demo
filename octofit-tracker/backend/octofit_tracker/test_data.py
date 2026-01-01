# FILE: octofit-tracker/backend/octofit_tracker/test_data.py

from bson import ObjectId

def get_test_data():
    return {
        "users": [
            {"_id": ObjectId(), "username": "user1", "email": "user1@example.com", "password": "password1"},
            {"_id": ObjectId(), "username": "user2", "email": "user2@example.com", "password": "password2"},
        ],
        "teams": [
            {"_id": ObjectId(), "name": "Team A", "members": []},
            {"_id": ObjectId(), "name": "Team B", "members": []},
        ],
        "activities": [
            {"_id": ObjectId(), "user": None, "activity_type": "Running", "duration": 3600},
            {"_id": ObjectId(), "user": None, "activity_type": "Cycling", "duration": 7200},
        ],
        "leaderboard": [
            {"_id": ObjectId(), "user": None, "score": 100},
            {"_id": ObjectId(), "user": None, "score": 200},
        ],
        "workouts": [
            {"_id": ObjectId(), "name": "Workout 1", "description": "Description 1"},
            {"_id": ObjectId(), "name": "Workout 2", "description": "Description 2"},
        ],
    }