from rest_framework.authtoken.models import Token
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def api_logout(request):
    if request.method == "POST":
        token = request.headers.get('Authorization')

        if token:
            token_key = token.split(" ")[1]
            Token.objects.filter(key=token_key).delete()

            return JsonResponse({"message": "Logged out"})
        
        return JsonResponse({"error": "No token provided"}, status=400)