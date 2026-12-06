from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.urls import reverse
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView
from .forms import ExerciseForm, WorkoutForm
from .models import Exercise, Workout


def home(request):
    return render(request, 'home.html')


@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


class SignUpView(CreateView):
    template_name = 'registration/signup.html'
    form_class = UserCreationForm
    success_url = '/auth/login/'


# Workout CRUD
class WorkoutListView(LoginRequiredMixin, ListView):
    model = Workout
    template_name = 'workout_list.html'
    context_object_name = 'workouts'

    def get_queryset(self):
        return Workout.objects.filter(user=self.request.user)


class WorkoutDetailView(LoginRequiredMixin, DetailView):
    model = Workout
    template_name = 'workout_detail.html'
    context_object_name = 'workout'

    def get_queryset(self):
        return Workout.objects.filter(user=self.request.user)


class WorkoutCreateView(LoginRequiredMixin, CreateView):
    model = Workout
    form_class = WorkoutForm
    template_name = 'workout_form.html'
    success_url = '/workouts/'

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class WorkoutUpdateView(LoginRequiredMixin, UpdateView):
    model = Workout
    form_class = WorkoutForm
    template_name = 'workout_form.html'
    context_object_name = 'workout'
    success_url = '/workouts/'

    def get_queryset(self):
        return Workout.objects.filter(user=self.request.user)


class WorkoutDeleteView(LoginRequiredMixin, DeleteView):
    model = Workout
    template_name = 'workout_confirm_delete.html'
    context_object_name = 'workout'
    success_url = '/workouts/'

    def get_queryset(self):
        return Workout.objects.filter(user=self.request.user)


# Exercise CRUD
class ExerciseCreateView(LoginRequiredMixin, CreateView):
    model = Exercise
    form_class = ExerciseForm
    template_name = 'exercise_form.html'

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['workout'].queryset = Workout.objects.filter(user=self.request.user)
        return form

    def get_success_url(self):
        return reverse('workout_detail', kwargs={'pk': self.object.workout.pk})


class ExerciseUpdateView(LoginRequiredMixin, UpdateView):
    model = Exercise
    form_class = ExerciseForm
    template_name = 'exercise_form.html'
    context_object_name = 'exercise'

    def get_queryset(self):
        return Exercise.objects.filter(workout__user=self.request.user)

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['workout'].queryset = Workout.objects.filter(user=self.request.user)
        return form

    def get_success_url(self):
        return reverse('workout_detail', kwargs={'pk': self.object.workout.pk})


class ExerciseDeleteView(LoginRequiredMixin, DeleteView):
    model = Exercise
    template_name = 'exercise_confirm_delete.html'
    context_object_name = 'exercise'

    def get_queryset(self):
        return Exercise.objects.filter(workout__user=self.request.user)

    def get_success_url(self):
        return reverse('workout_detail', kwargs={'pk': self.object.workout.pk})