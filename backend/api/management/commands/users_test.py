from django.core.management.base import BaseCommand
from api.models import User


class Command(BaseCommand):
    help = 'Creates application data'
    def handle(self, *args, **kwargs):
        # create test users 
        usernames = ['yugi', 'yusei']
        
        if User.objects.count() < 2:
            for user in usernames:
                User.objects.create_user(username=user, password=f'test_{user}')
            print('Users created successfully')