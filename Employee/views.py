from django.shortcuts import render

def directory(request):
    employees = [
        {'name': 'Anita', 'job': 'Manager', 'salary': 50000, 'full_time': True},
        {'name': 'Rohit', 'job': 'Developer', 'salary': 40000, 'full_time': True},
        {'name': 'Meena', 'job': 'Designer', 'salary': 25000, 'full_time': False},
    ]

    return render(request, 'empdr.html', {'employees': employees})