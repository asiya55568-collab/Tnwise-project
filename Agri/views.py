from django.shortcuts import render, redirect


def home(request):
    return render(request, 'home.html')


def login_view(request):

    if request.method == "POST":

        role = request.POST.get("role")

        if role == "consumer":
            return redirect("/consumer")

        elif role == "farmer":
            return redirect("/farmer")

        elif role == "industry":
            return redirect("/industry")

        elif role == "investor":
            return redirect("/investor")

    return render(request, "login.html")


def consumer_dashboard(request):
    return render(request, "consumer_dashboard.html")