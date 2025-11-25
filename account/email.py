from django.core.mail import send_mail
from django.conf import settings
from .models import Users

import random

def send_otp_email_via(email):
    try:
        otp= random.randint(100000, 999999)
        subject= 'Your account verififcation email'
        message= f"your OTP {otp}"

        email_form= settings.EMAIL_HOST_USER
        print(email)

        send_mail(subject, message, email_form, [email])

        try:
            user= Users.objects.get(email=email)
            user.otp= otp

            user.save()

        except Users.DoesNotExist():
            print(f"your email {email} does't exits")


    except Exception as e:
        print(f"ERROR Sending OTP {e}")
        return None
    