from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Enrollment
from .serializers import EnrollmentSerializer

@api_view(['GET', 'POST'])
def enrollment_list(request):

    if not request.user.is_authenticated:
        return Response({"error": "Login required"}, status=401)

    if request.method == 'GET':
        enrollments = Enrollment.objects.filter(user=request.user)
        serializer = EnrollmentSerializer(enrollments, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        course_id = request.data.get('course')

        if Enrollment.objects.filter(user=request.user, course_id=course_id).exists():
            return Response(
                {"error": "Already enrolled in this course"},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = EnrollmentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)  
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def enrollment_detail(request, pk):

    if not request.user.is_authenticated:
        return Response({"error": "Login required"}, status=401)

    try:
        enrollment = Enrollment.objects.get(pk=pk, user=request.user)
    except Enrollment.DoesNotExist:
        return Response({"error": "Enrollment not found"}, status=404)

    enrollment.delete()
    return Response({"message": "Unenrolled successfully"}, status=204)