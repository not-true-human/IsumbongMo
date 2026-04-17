from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages

@login_required
def pagepage(request):
    return render(request, "mainapp/userpage.html")