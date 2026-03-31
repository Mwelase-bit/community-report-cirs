from django.shortcuts import render

def home(request):
    return render(request, 'reports/home.html')

def report_issue(request):
    return render(request, 'reports/report_issue.html')
