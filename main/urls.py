from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("sign-up/", views.sign_up, name="sign_up"),
    path("login/", views.LoginView.as_view(), name="login"),
    path("logout/", views.LogoutView.as_view(), name="logout"),
    path("complete/<int:task_id>/", views.complete_task, name="complete_task"),
    path(
        "delete/<str:task_id>/", views.delete_task, name="delete_task"
    ),  # path should be delete/<int:task_id>/, str is to allow sql injection
]
