from django.urls import path
from .views import (
    create_workout, get_workouts, workout_detail, get_sets, create_set, set_detail,
    workout_list_view, workout_create_view, workout_detail_view, add_set_view,
)

urlpatterns = [
    # Template views
    path('', workout_list_view, name='workout_list_view'),
    path('workouts/new/', workout_create_view, name='workout_create_view'),
    path('workouts/<int:workout_id>/', workout_detail_view, name='workout_detail_view'),
    path('workouts/<int:workout_id>/add-set/', add_set_view, name='add_set_view'),

    # API views
    path('api/workouts/', get_workouts, name='get_workouts'),
    path('api/workouts/create/', create_workout, name='create_workout'),
    path('api/workouts/<int:workout_id>/', workout_detail, name='workout_detail'),
    path('api/sets/', get_sets, name='get_sets'),
    path('api/sets/create/', create_set, name='create_set'),
    path('api/sets/<int:set_id>/', set_detail, name='set_detail'),
]