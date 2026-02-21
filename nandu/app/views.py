from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Students
from .models import RegisterUser
from .models import messages
from django.contrib.auth import authenticate, login, logout


def hello(request):
    return render(request, 'hello.html')


def register(request):
    return render(request, 'register.html')


def hello(request):
    # Correct condition
    if request.method == 'POST':
        data = request.POST
        name = data.get('name')
        email = data.get('email')
        age = data.get('age')
        address = data.get('address')

        Students.objects.create(
            name=name,
            age=age,
            email=email,
            address=address,
        )
        print("The data is added successfully")

        return redirect('/')   # Good practice after POST

    # Get all records
    stu = Students.objects.all()

    # Search functionality
    if request.GET.get('search'):
        stu = Students.objects.filter(
            name__icontains=request.GET.get('search')
        )

    con = {'hell': stu}
    return render(request, "hello.html", con)


def dell(request, id):
    stu = Students.objects.get(id=id)
    stu.delete()
    return redirect('/')


def upda(request, id):
    record = Students.objects.get(id=id)

    if request.method == 'POST':
        data = request.POST
        record.name = data.get('name')
        record.email = data.get('email')
        record.age = data.get('age')
        record.address = data.get('address')

        record.save()
        print("The Data is Updated Successfully")
        return redirect('/')

    con = {'hell': record}
    return render(request, "update.html", con)

def register(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = user.objects.filter(username = username)
        if(user.exits()):
            messages.error(request,"username is invalid")
            return redirect('/login/')

        RegisterUser.objects.create(
            first_name=first_name,
            last_name=last_name,
            username=username,
            password=password
        )

        return redirect('/')   # after register go to home

    return render(request, 'register.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'hello.html')
    