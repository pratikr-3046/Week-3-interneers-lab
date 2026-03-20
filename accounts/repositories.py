from .models import Account

class AccountRepository:
    def create_trial_user(self):
        return Account.objects.create_trial()

    def get_account_by_id(self, account_id):
        return Account.objects.filter(id=account_id).first()

    def expire_trials(self):
        Account.objects.expire_old_trials()