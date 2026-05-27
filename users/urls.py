from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("profile/", views.profile, name="profile"),
    path("sozlamalar/", views.sozlamalar, name="sozlamalar"),
    path("chat/", views.chat, name="chat"),
    path("create-post/", views.create_post, name="create_post"),
    path("send-message/", views.send_message, name="send_message"),
    path("send-message/", views.send_message),
    path("get-messages/", views.get_messages),
    path("login/", views.login_view),
    path("register/", views.register),
    path("login/", views.login_view, name="login"),
]