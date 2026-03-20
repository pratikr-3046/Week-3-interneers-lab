from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .services import AccountService

@csrf_exempt
def create_trial_view(request):
    if request.method == 'POST':
        AccountService().onboard_new_trial()
        return JsonResponse({"message": "account created"})
    return JsonResponse({"error": "POST required"})

@csrf_exempt
def upgrade_view(request, account_id):
    if request.method == 'POST':
        try:
            updated_account = AccountService().upgrade_account(account_id)
            return JsonResponse({
                "message": "upgraded", 
                "new_status": updated_account.status
            })
        except Exception as e:
            return JsonResponse({"error": str(e)})
    return JsonResponse({"error": "POST required"})

@csrf_exempt
def expire_trials_view(request):
    if request.method == 'POST':
        AccountService().process_expired_trials()
        return JsonResponse({"message": "old trials expired"})
    return JsonResponse({"error": "POST required"})