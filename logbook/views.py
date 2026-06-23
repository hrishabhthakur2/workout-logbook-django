from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import render, redirect, get_object_or_404
from .models import Set, Workout
from .serializers import SetSerializer, WorkoutSerializer


# --- Template views ---

def workout_list_view(request):
    workouts = Workout.objects.all().order_by('-date')
    return render(request, 'logbook/workout_list.html', {'workouts': workouts})


def workout_create_view(request):
    if request.method == 'POST':
        name = request.POST.get('workout_name')
        Workout.objects.create(workout_name=name)
        return redirect('workout_list_view')
    return render(request, 'logbook/workout_form.html')


def workout_detail_view(request, workout_id):
    workout = get_object_or_404(Workout, id=workout_id)
    return render(request, 'logbook/workout_detail.html', {'workout': workout})


def add_set_view(request, workout_id):
    workout = get_object_or_404(Workout, id=workout_id)
    if request.method == 'POST':
        Set.objects.create(
            workout=workout,
            exercise=request.POST.get('exercise'),
            weight=request.POST.get('weight'),
            reps=request.POST.get('reps'),
            rir=request.POST.get('rir'),
        )
        return redirect('workout_detail_view', workout_id=workout.id)
    return render(request, 'logbook/set_form.html', {'workout': workout})


@api_view(['GET'])
def get_workouts(request):
    if request.method == 'GET':
        workouts = Workout.objects.all()
        serializer = WorkoutSerializer(workouts, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    

@api_view(['POST'])
def create_workout(request):
    if request.method == 'POST':
        serializer = WorkoutSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_201_CREATED)
    return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def workout_detail(request, workout_id):

    try:
        workout = Workout.objects.get(id=workout_id)
    except Workout.DoesNotExist:
        return Response(status = status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        workout = WorkoutSerializer(workout)
        return Response(workout.data, status = status.HTTP_200_OK)
    
    elif request.method == 'PUT':
        serializer = WorkoutSerializer(workout, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)
        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)
        
    elif request.method == 'DELETE':
        workout.delete()
        return Response(status = status.HTTP_204_NO_CONTENT)


#get all sets
@api_view(['GET'])
def get_sets(request):
    if request.method=='GET':
        sets = Set.objects.all()
        serializer = SetSerializer(sets, many=True)
        return Response(serializer.data, status = status.HTTP_200_OK)
    
@api_view(['POST'])
def create_set(request):
    if request.method == 'POST':
        serializer = SetSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_201_CREATED)
    return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def set_detail(request, set_id):

    try:
        set_obj = Set.objects.get(id=set_id)
    except Set.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = SetSerializer(set_obj)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == 'PUT':
        serializer = SetSerializer(set_obj, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        set_obj.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)