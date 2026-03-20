import datetime
from django.utils import timezone
from mongoengine import Document, StringField, DateTimeField, QuerySet

STATUS_CHOICES = [
    ("trial", "Person has started"),
    ("signedup", "Person has paid"),
    ("expired", "Person has not paid")
]

TRIAL_DURATION = datetime.timedelta(days=30)

class AccountQuerySet(QuerySet):
    def create_trial(self):
        account = self._document(status='trial')
        account.save()
        return account

    def create_signup(self):
        account = self._document(status='signedup', signup_date=timezone.now())
        account.save()
        return account

    def expire_old_trials(self):
        cutoff = timezone.now() - TRIAL_DURATION
        self.filter(status='trial', created__lte=cutoff).update(set__status='expired')


class Account(Document):
    created = DateTimeField(default=timezone.now)
    status = StringField(choices=STATUS_CHOICES, max_length=20)
    signup_date = DateTimeField(null=True)

    meta = {
        'queryset_class': AccountQuerySet,
    }

    def signup(self):
        assert self.status in ('trial', 'expired')
        self.status = 'signedup'
        self.signup_date = timezone.now()
        self.save()