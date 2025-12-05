from django.shortcuts import render

# Create your views here.
# views.py
from django.shortcuts import render, redirect
from django.contrib.auth import logout 
from django.contrib.auth.decorators import login_required

# def signin_view(request):
#     if request.method == "POST":
#         email = request.POST.get("email")
#         password = request.POST.get("password")

#         user = authenticate(request, username=email, password=password)

#         if user is not None:
#             login(request, user)
#             return redirect("home")
#         else:
#             return render(request, "signin.html", {"error": "Invalid credentials"})

#     return render(request, "signin.html")


# @login_required
# def home_view(request):
#     return render(request, "home.html")


# def logout_view(request):
#     logout(request)
#     return redirect("signin")





# def signin(request):
#     return redirect('social:begin',backend='google-oauth2')

# def logout_view(request):
#     logout(request)
#     return redirect('/')

# @login_required
# def home(request):
#     return render(request,'home.html')



from django.shortcuts import render, redirect
from django.contrib.auth import  logout


def signin(request):
    return redirect('social:begin', backend='google-oauth2')


def logout_view(request):
    logout(request)            # ❌ RECURSION ERROR
    return redirect('/')


def home(request):
    return render(request, 'home.html')

