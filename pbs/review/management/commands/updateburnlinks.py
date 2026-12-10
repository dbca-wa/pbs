import logging

from django.core.management.base import BaseCommand, CommandError
from pbs.review.models import BurnProgramLink

logger = logging.getLogger('pbs')

class Command(BaseCommand):
    help = 'Updates the links between ePFP data and the spatial geodatabase.'

    def add_arguments(self, parser):
        pass

    def handle(self, *args, **options):
        try:
            BurnProgramLink.populate()
        except Exception as e:
            logger.exception('Failed to update burn program links')
            raise CommandError(str(e)) from e

        self.stdout.write('Burn Program successfully linked.')

