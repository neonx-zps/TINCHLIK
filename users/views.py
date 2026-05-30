from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.models import User
import json

from .models import Profile, Message, Post


# =========================
# HOME PAGE
# =========================
def home(request):
    profile = None

    if request.user.is_authenticated:
        profile, _ = Profile.objects.get_or_create(user=request.user)
        

    return render(request, "index.html", {
        "profile": profile
    })


# =========================
# PROFILE VIEW + EDIT
# =========================
@login_required(login_url="/login/")
def profile(request):

    profile, _ = Profile.objects.get_or_create(user=request.user)
    

    if request.method == "POST":
        

        name = request.POST.get("name", "").strip()
        bio = request.POST.get("bio", "").strip()

        profile.name = name
        profile.bio = bio

        if request.FILES.get("avatar"):
            profile.avatar = request.FILES["avatar"]

        profile.save()

        return redirect("/profile/")

    return render(request, "users/profile.html", {
        "profile": profile
    })


# =========================
# REGISTER
# =========================
def register(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            return render(request, "users/register.html", {
                "error": "Username band"
            })

        User.objects.create_user(
            username=username,
            password=password
        )

        return redirect("/login/")

    return render(request, "users/register.html")


# =========================
# LOGIN
# =========================
def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect("/")
        else:
            return render(request, "users/login.html", {
                "error": "Login yoki parol noto‘g‘ri"
            })

    return render(request, "users/login.html")


# =========================
# INDEX PAGE
# =========================
def index(request):

    posts = Post.objects.select_related("user").order_by("-created_at")
    users = Profile.objects.select_related("user").all()

    return render(request, "index.html", {
        "posts": posts,
        "users": users,
    })


# =========================
# CREATE POST
# =========================
@login_required(login_url="/login/")
def create_post(request):

    if request.method == "POST":

        text = request.POST.get("text", "").strip()

        if text:
            Post.objects.create(
                user=request.user,
                text=text
            )

    return redirect("/")


# =========================
# CHAT SEND MESSAGE
# =========================
@csrf_exempt
def send_message(request):

    if request.method == "POST":

        data = json.loads(request.body)
        msg = data.get("message", "").strip()

        if request.user.is_authenticated and msg:

            Message.objects.create(
                user=request.user,
                text=msg
            )

            return JsonResponse({"status": "ok"})

    return JsonResponse({"status": "error"})


# =========================
# GET MESSAGES
# =========================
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


# =========================
# SOZLAMALAR
# =========================
def sozlamalar(request):
    return render(request, "users/sozlamalar.html")


# =========================
# CHAT PAGE
# =========================
def chat(request):
    return render(request, "chat/chat.html")