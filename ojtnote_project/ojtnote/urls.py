from django.urls import path
from django.shortcuts import redirect
from django.contrib.auth import views as auth_views
from . import views

# ここで関数を定義
def redirect_to_login(request):
    return redirect('login')

urlpatterns = [
    path('', redirect_to_login),  # ← 空URLはログインにリダイレクト
    path('login/', auth_views.LoginView.as_view(template_name='ojtnote/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('top/', views.top, name='top'),
    path("note/<int:year>/<str:trainee_id>/", views.ojt_note, name='ojt_note'),
]
