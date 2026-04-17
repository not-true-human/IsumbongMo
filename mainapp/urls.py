from django.urls import path
from . import userregister
from . import userlogin
from . import userpage
from . import api_userlogin
from . import userlogout
from . import api_userlogout

urlpatterns = [
    path('register/', userregister.register, name='register'),
    path('login/', userlogin.login, name='login'),
    path('userpage/', userpage.pagepage, name='userpage'),
    path('api/login/', api_userlogin.api_login, name='api_login'),
    path('logout/', userlogout.user_logout, name='logout'),
    path('api/logout', api_userlogout.api_logout, name='api_logout'),
]
