from .repositories import AccountRepository

class AccountService:
    def __init__(self):
        self.repository = AccountRepository()

    def onboard_new_trial(self):
        return self.repository.create_trial_user()

    def upgrade_account(self, account_id):
        account = self.repository.get_account_by_id(account_id)
        if not account:
            raise ValueError("not found")
        
        account.signup()
        return account

    def process_expired_trials(self):
        self.repository.expire_trials()