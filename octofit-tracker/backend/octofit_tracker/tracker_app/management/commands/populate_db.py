from django.core.management.base import BaseCommand
from octofit_tracker.tracker_app.models import User, Team, Activity, Leaderboard, Workout
from django.conf import settings
from pymongo import MongoClient
from bson import ObjectId

class Command(BaseCommand):
    help = 'Populate the database with test data for users, teams, activity, leaderboard, and workouts'

    def handle(self, *args, **kwargs):
        # Connect to MongoDB
        client = MongoClient(settings.DATABASES['default']['HOST'], settings.DATABASES['default']['PORT'])
        db = client[settings.DATABASES['default']['NAME']]

        # Drop existing collections
        db.tracker_app_user.drop()
        db.tracker_app_team.drop()
        db.tracker_app_activity.drop()
        db.tracker_app_leaderboard.drop()
        db.tracker_app_workout.drop()

        # Create users
        users = [
            User(username='paulocto', email='paulocto@mergington.edu', password='pauloctopassword'),
            User(username='jessicacat', email='jessicacat@mergington.edu', password='jessicacatpassword'),
            User(username='alexrunner', email='alexrunner@mergington.edu', password='alexrunnerpassword'),
            User(username='samswim', email='samswim@mergington.edu', password='samswimpassword'),
            User(username='taylorfit', email='taylorfit@mergington.edu', password='taylorfitpassword'),
        ]
        User.objects.bulk_create(users)

        # Create teams
        team1 = Team(name='Blue Team')
        team1.save()
        team2 = Team(name='Gold Team')
        team2.save()

        # Create activities
        activities = [
            Activity(activity_type='Cycling', duration=3600),
            Activity(activity_type='Crossfit', duration=7200),
            Activity(activity_type='Running', duration=5400),
            Activity(activity_type='Strength', duration=1800),
            Activity(activity_type='Swimming', duration=4500),
        ]
        Activity.objects.bulk_create(activities)

        # Create leaderboard entries
        leaderboard_entries = [
            Leaderboard(score=100),
            Leaderboard(score=90),
            Leaderboard(score=95),
            Leaderboard(score=85),
            Leaderboard(score=80),
        ]
        Leaderboard.objects.bulk_create(leaderboard_entries)

        # Create workouts
        workouts = [
            Workout(name='Cycling Training', description='Training for a road cycling event'),
            Workout(name='Crossfit', description='Training for a crossfit competition'),
            Workout(name='Running Training', description='Training for a marathon'),
            Workout(name='Strength Training', description='Training for strength'),
            Workout(name='Swimming Training', description='Training for a swimming competition'),
        ]
        Workout.objects.bulk_create(workouts)

        self.stdout.write(self.style.SUCCESS('Successfully populated the database with test data.'))