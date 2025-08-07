from django.shortcuts import render

def about_us(request):
    return render(request, 'about/about.html')

def our_mission(request):
    return render(request, 'about/mission.html')

def our_team(request):
    return render(request, 'about/team.html')

