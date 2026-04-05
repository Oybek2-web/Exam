from django.contrib.sites import requests
from django.shortcuts import render, redirect


def google_redirect(request):
    params = {
        "client_id":     settings.GOOGLE_CLIENT_ID,
        "redirect_uri":  settings.GOOGLE_REDIRECT_URI,
        "response_type": "code",
        "scope":         "openid email profile",
    }
    url = f"{settings.GOOGLE_AUTH_URL}?{urlencode(params)}"
    return redirect(url)

def google_callback(request):
    code = request.GET.get("code")

    # 1. code → token
    token_data = requests.post(settings.GOOGLE_TOKEN_URL, data={
        "code": code,
        "client_id":     settings.GOOGLE_CLIENT_ID,
        "client_secret": settings.GOOGLE_CLIENT_SECRET,
        "redirect_uri":  settings.GOOGLE_REDIRECT_URI,
        "grant_type":    "authorization_code",
    }).json()

    # 2. token → user ma'lumotlari
    user_info = requests.get(
        settings.GOOGLE_USER_INFO_URL,
        headers={"Authorization": f"Bearer {token_data['access_token']}"}
    ).json()

    # 3. foydalanuvchini topish yoki yaratish
    user, created = User.objects.get_or_create(
        email=user_info['email'],
        defaults={
            "username": ______,   # to'ldiring
            "first_name": ______, # to'ldiring
        }
    )

    login(request, user)
    return redirect('accounts:list')

# Create your views here.
