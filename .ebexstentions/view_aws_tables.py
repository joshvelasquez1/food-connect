
from django.core.management.base import BaseCommand
from django.db import connection


class Command(BaseCommand):
    help = "View tables in the AWS production database"

    def handle(self, *args, **options):
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT table_name
                FROM information_schema.tables
                WHERE table_schema = 'public'
                ORDER BY table_name;
            """)

            tables = cursor.fetchall()

            self.stdout.write("DATABASE TABLES:")
            for table in tables:
                self.stdout.write(table[0])
