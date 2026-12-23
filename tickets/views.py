from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.exceptions import PermissionDenied
from django.views.generic import ListView, DetailView, CreateView, UpdateView

from .models import Ticket
from .forms import TicketForm


class TicketListView(LoginRequiredMixin, ListView):
    model = Ticket
    template_name = 'ticket_list.html'
    context_object_name = 'tickets'
    # Show newest tickets first
    ordering = ['-created_at']


class TicketDetailView(LoginRequiredMixin, DetailView):
    model = Ticket
    template_name = 'ticket_detail.html'
    context_object_name = 'ticket'


class TicketCreateView(LoginRequiredMixin, CreateView):
    model = Ticket
    form_class = TicketForm
    template_name = 'ticket_form.html'

    def form_valid(self, form):
        # Automatically set the currently logged-in user as the reporter
        form.instance.reporter = self.request.user
        return super().form_valid(form)


class TicketUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Ticket
    form_class = TicketForm
    template_name = 'ticket_form.html'

    def test_func(self):
        # Allow editing ONLY if the logged-in user is the ticket's original reporter
        ticket = self.get_object()
        return ticket.reporter == self.request.user

    def handle_no_permission(self):
        # Unauthenticated users go to the login page; authenticated non-owners get 403 Forbidden
        if not self.request.user.is_authenticated:
            return super().handle_no_permission()
        raise PermissionDenied('You do not have permission to edit this ticket.')