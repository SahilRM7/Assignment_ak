# Q.1
#By default, Django signals are synchronous.The signal handler runs immediately when the signal is sent, blocking further execution until the handler completes.
import time
import logging
from django.db.models.signals import post_save
from django.contrib.auth.models import User
from django.dispatch import receiver

logger = logging.getLogger(__name__)

@receiver(post_save, sender=User)
def slow_signal_handler(sender, instance, **kwargs):
    logger.warning("Signal handler started") # 2nd
    time.sleep(4)  # Simulate a slow operation
    logger.warning("Signal handler finished") # 3rd

def test_signal_view(request):
    logger.warning("Before creating user") # 1st
    User.objects.create(username="signal_test_user")
    logger.warning("After creating user") # 4th
    return HttpResponse("Check logs")

# Q.2
# Yes.By default, Django signals run in the same thread as the code that triggered them.
import threading
import logging
from django.db.models.signals import post_save
from django.contrib.auth.models import User
from django.dispatch import receiver

logger = logging.getLogger(__name__)

@receiver(post_save, sender=User)
def thread_check_handler(sender, instance, **kwargs):
    logger.warning(f"Signal running in thread: {threading.current_thread().name}") # 2nd : MainThread

def test_thread_view(request):
    logger.warning(f"Caller running in thread: {threading.current_thread().name}") # 1st : MainThread
    User.objects.create(username="thread_test_user")
    return HttpResponse("Check logs")


# Q.3
# Yes, by default signals run in the same database transaction
import logging
from django.db import transaction
from django.db.models.signals import post_save
from django.contrib.auth.models import User
from django.dispatch import receiver

logger = logging.getLogger(__name__)

@receiver(post_save, sender=User)
def transactional_handler(sender, instance, **kwargs):
    logger.warning("Signal handler: creating another user inside transaction")
    User.objects.create(username="user_created_in_signal")

def test_transaction_view(request):
    try:
        with transaction.atomic():
            User.objects.create(username="main_user")
            raise Exception("Force rollback")  # same transaction no user rollback
    except:
        pass  # outside transaction signal_user there
    logger.warning(f"Users in DB: {User.objects.values_list('username', flat=True)}")
    return HttpResponse("Check logs")

