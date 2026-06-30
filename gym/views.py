from django.shortcuts import render
from . models import membership


def membership(requerst):
    if request.method == "POST":
        fullname=request.POST.get("fullname")
        email=request.POST.get("email")
        phone=request.POST.get("phone")
        membership_plan=request.POST.get("membership_plan")
        join_date=request.POST.get("join_date")

        membership.objects.create(
            fullname=fullname,
            email=email,
            phone=phone,
            membership_plan=membership_plan,
            join_date=join_date
        )

        return render(request,"membership.html")   


def home(request):
    return render(request, 'fitness website/home.html')

def about(request):
    return render(request, 'fitness website/about.html')

def  branches(request):
    return render(request, 'fitness website/branches.html')

def facilities(request):
    return render(request, 'fitness website/facilities.html')

def services(request):
    return render(request,'fitness website/services.html')

def franchise(request):
    return render(request,'fitness website/own-franchise.html')



