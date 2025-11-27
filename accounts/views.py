from django.contrib.auth.decorators import login_required

from django.shortcuts import render

from django.views.generic import CreateView, TemplateView
from.forms import CustomUserCreationForm
from django.urls import reverse_lazy

class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    template_name = "signup.html"
    success_url = reverse_lazy('accounts:signup_success')

    def form_valid(self, form):
        user = form.save()
        self.object = user
        return super().form_valid(form)
class SignUpSuccessView(TemplateView):
    template_name = "signup_success.html"
        

@login_required
def edit_profile(request):
  return render(request, "fluffy/mypage_rite.html")

