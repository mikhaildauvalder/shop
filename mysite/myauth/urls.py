from django.contrib.auth.views import LoginView
from django.urls import path
from .views import (logout_view,
                    set_cookie_view,
                    get_cookie_view,
                    set_session_view,
                    get_session_view,
                    AboutMe,
                    RegisterView,
                    ProfileUpdateView,
                    UsersListView,
                    HelloView,
                    )

app_name = 'myauth'

urlpatterns = [
                path('hello/', HelloView.as_view(), name='hello'),
                path('login/',
                    LoginView.as_view(template_name='myauth/login.html',
                                      redirect_authenticated_user=True,
                                      ),
                    name='login',
                    ),
               path('logout/', logout_view, name='logout'),
               path('about-me/', AboutMe.as_view(), name='about-me'),
               path('update-profile/<int:pk>/', ProfileUpdateView.as_view(), name='profile-update'),
               path('register/', RegisterView.as_view(), name='register'),
               path('cookies/get', get_cookie_view, name='get-cookies'),
               path('cookies/set', set_cookie_view, name='set-cookies'),
               path('session/set', set_session_view, name='set-csession'),
               path('session/get', get_session_view, name='get-csession'),
               path('users-list/', UsersListView.as_view(), name='users-list')
]