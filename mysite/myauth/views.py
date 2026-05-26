from django.contrib.auth import logout, authenticate, login
from django.contrib.auth.decorators import permission_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import UserPassesTestMixin
from django.contrib.auth.models import User
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect
from django.urls import reverse, reverse_lazy
from django.utils.translation import gettext_lazy as _
from django.views import View
from django.views.generic import CreateView, TemplateView, UpdateView, ListView, DetailView
from myauth.models import Profile


class HelloView(View):
    new_message = _('Hello World')
    def get(self, request: HttpRequest) -> HttpResponse:
        return HttpResponse(f'<h1>{self.new_message}</h1>')

class RegisterView(CreateView):
    form_class = UserCreationForm
    template_name = 'myauth/register.html'
    def form_valid(self, form):
        response = super().form_valid(form)
        Profile.objects.create(user=self.object)
        username = form.cleaned_data.get('username')
        password = form.cleaned_data.get('password1')
        user = authenticate(self.request, username=username, password=password)
        login(request=self.request, user=user)
        return response
    def get_success_url(self):
        return reverse('myauth:about-me', kwargs={'pk': self.object.pk})

class AboutMe(UpdateView):
    template_name = 'myauth/about-me.html'
    model = Profile
    fields = ['avatar']

    def get_object(self, queryset = None):
        user = self.request.user
        profile, created = Profile.objects.get_or_create(user=user)
        return profile
    def get_success_url(self):
        return reverse_lazy('myauth:about-me')


class ProfileUpdateView(UserPassesTestMixin, UpdateView):
    def test_func(self):
        profile = self.get_object()
        return self.request.user.is_superuser or profile.user == self.request.user
    model = Profile
    fields = ['avatar', 'bio']
    template_name_suffix = '_update_form'

    def get_object(self, queryset=None):
        user_pk = self.kwargs['pk']
        user = User.objects.get(pk=user_pk)
        return user.profile

    def get_success_url(self):
        return reverse_lazy('myauth:users_list')

class UsersListView(ListView):
    template_name = 'myauth/users-list.html'
    queryset = User.objects.all()
    context_object_name = 'users'

def logout_view(request: HttpRequest):
    logout(request)
    return redirect(reverse('myauth:login'))

def set_cookie_view(request: HttpRequest) -> HttpResponse:
    response = HttpResponse('Cookie set')
    response.set_cookie('fizz', 'buzz', max_age=5000)
    return response

def get_cookie_view(request: HttpRequest) -> HttpResponse:
    value = request.COOKIES.get('fizz', 'default_value')
    return HttpResponse(f"Cookie's value {value}")

@permission_required('myauth:view_profile', raise_exception=True)
def set_session_view(request: HttpRequest) -> HttpResponse:
    request.session['fizz'] = 'buzz'
    return HttpResponse('Session set')

def get_session_view(request: HttpRequest) -> HttpResponse:
    value = request.session.get('fizz', 'default_value')
    return HttpResponse(f"Session's value {value}")