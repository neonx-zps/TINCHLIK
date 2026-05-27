from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Message
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

from django.shortcuts import render, redirect
from .models import Profile

def profile(request):

    if not request.user.is_authenticated:
        return redirect("/login/")

    profile, created = Profile.objects.get_or_create(user=request.user)

    return render(request, "users/profile.html", {
        "profile": profile
    })


@login_required(login_url="/login/")
def profile(request):

    profile, created = Profile.objects.get_or_create(user=request.user)

    return render(request, "users/profile.html", {
        "profile": profile
    })

def register(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            return render(request, "users/register.html", {
                "error": "Bu username band"
            })

        user = User.objects.create_user(
            username=username,
            password=password
        )

        user.save()

        return redirect("/login/")

    return render(request, "users/register.html")

def login_view(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("/")  # home ga qaytadi
        else:
            return render(request, "users/login.html", {
                "error": "Login yoki parol noto‘g‘ri"
            })

    return render(request, "users/login.html")


def home(request):
    return render(request, "index.html")

@login_required
def profile(request):
    return render(request, "users/profile.html")

def sozlamalar(request):
    return render(request, "users/sozlamalar.html")
def chat(request):
    return render(request, "chat/chat.html")

def profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        profile.name = request.POST.get("name")
        profile.bio = request.POST.get("bio")

        # 🔥 RASM ALMASHTIRISH
        if request.FILES.get("avatar"):
            profile.avatar = request.FILES["avatar"]

        profile.save()
        return redirect("profile")

    return render(request, "users/profile.html", {"profile": profile})

def home(request):
    profile = None

    if request.user.is_authenticated:
        profile = Profile.objects.get_or_create(user=request.user)[0]

    return render(request, "index.html", {
        "profile": profile
    })

def index(request):
    posts = Post.objects.select_related("user").order_by("-created_at")
    users = Profile.objects.select_related("user").all()

    return render(request, "index.html", {
        "posts": posts,
        "users": users,
    })

def create_post(request):
    if request.method == "POST":
        text = request.POST.get("text")

        if request.user.is_authenticated and text:
            Post.objects.create(
                user=request.user,
                text=text
            )

    return redirect("/")

@csrf_exempt
def send_message(request):
    if request.method == "POST":
        data = json.loads(request.body)
        msg = data.get("message")

        if request.user.is_authenticated and msg:
            Message.objects.create(
                user=request.user,
                text=msg
            )

            return JsonResponse({"status": "ok"})

    return JsonResponse({"status": "error"})

def send_message(request):
    if request.method == "POST":
        data = json.loads(request.body)
        msg = data.get("message")

        if request.user.is_authenticated and msg:
            Message.objects.create(
                user=request.user,
                text=msg
            )
            return JsonResponse({"status": "ok"})

    return JsonResponse({"status": "error"})

def get_messages(request):
    msgs = Message.objects.all().order_by("created_at")

    data = []
    for m in msgs:
        data.append({
            "user": m.user.username,
            "text": m.text,
            "time": m.created_at.strftime("%H:%M")
        })

    return JsonResponse(data, safe=False)