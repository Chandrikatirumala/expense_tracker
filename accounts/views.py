from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages


def signup(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']


        if User.objects.filter(username=username).exists():

            messages.error(
                request,
                "Username already exists"
            )

        else:

            user = User.objects.create_user(
                username=username,
                password=password
            )

            user.save()

            return redirect('login')


    return render(
        request,
        'accounts/signup.html'
    )

from django.contrib.auth import authenticate, login


def user_login(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']


        user = authenticate(
            request,
            username=username,
            password=password
        )


        if user is not None:

            login(request, user)

            return redirect('expense_list')


    return render(
        request,
        'accounts/login.html'
    )
