from django.contrib.auth.views import LoginView
from django.urls import reverse

class RoleBasedLoginView(LoginView):

    template_name = 'registration/login.html'

    def get_success_url(self):
        role = self.request.user.role

        if role == 'admin':
            return reverse('dashboard')

        elif role in ['staff', 'mechanic']:
            return reverse('staff_dashboard')

        elif role == 'customer':
            return reverse('home')

        return reverse('login')