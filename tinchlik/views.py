import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Message
from django.shortcuts import render
from .models import Post
from .models import Profile
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Profile
from .models import Profile
from django.shortcuts import render

def index(request):
    profiles = Profile.objects.all()

    return render(request, 'index.html', {
        'profiles': profiles
    })

def profile(request):

    if not request.user.is_authenticated:
        return redirect("/login/")   # yoki /register/

    profile, created = Profile.objects.get_or_create(user=request.user)

    return render(request, "users/profile.html", {
        "profile": profile
    })

@login_required(login_url="/login/")
def profile(request):
    profile = Profile.objects.get(user=request.user)

    return render(request, "users/profile.html", {
        "profile": profile
    })

def index(request):
    return render(request, "index.html")


def get_messages(request):
    msgs = Message.objects.all().order_by("-id")[:50]

    data = []
    for m in msgs:
        data.append({
            "user": m.user.username,
            "text": m.text
        })

    return JsonResponse(data, safe=False)


@csrf_exempt
def send_message(request):
    data = json.loads(request.body)
    msg = data["message"]

    Message.objects.create(
        user=request.user,
        text=msg
    )

    return JsonResponse({"status": "ok"})

def home(request):
    posts = Post.objects.all().order_by("-created_at")
    users = Profile.objects.all()

    return render(request, "index.html", {
        "posts": posts,
        "users": users
    })
