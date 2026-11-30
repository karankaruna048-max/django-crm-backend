from celery import shared_task
import time

@shared_task
def send_welcome_email(email):

    print("sending email to :",email)

    time.sleep(5)

    print("email sent successfully...")

    return "email completed"

#task retries
@shared_task(
    bind=True,
    max_retries=3
)
def send_email_task(self, email):

    try:

        # Actual email sending logic

        pass

    except Exception as exc:

        raise self.retry(
            exc=exc,
            countdown=10
        )