from django.shortcuts import render, get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .models import Task
from .serializers import (
    TaskSerializer,
    TaskUpdateSerializer,
    TaskReportSerializer
)

from users.api_permissions import IsAdminOrSuperAdmin
from users.decorators import superadmin_required


# ------------------------
# API Views
# ------------------------
class UserTaskListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        tasks = Task.objects.filter(assigned_to=request.user)
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data)


class TaskUpdateView(APIView):
    permission_classes = [IsAuthenticated]

    def put(self, request, id):
        task = get_object_or_404(Task, id=id)

        if task.assigned_to != request.user:
            return Response(
                {"error": "You are not allowed to update this task."},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = TaskUpdateSerializer(
            task, data=request.data, partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class TaskReportView(APIView):
    permission_classes = [IsAuthenticated, IsAdminOrSuperAdmin]

    def get(self, request, id):
        task = get_object_or_404(Task, id=id)

        if task.status != 'COMPLETED':
            return Response(
                {"error": "Task is not completed yet."},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = TaskReportSerializer(task)
        return Response(serializer.data)


# ------------------------
# Template View (SuperAdmin)
# ------------------------
@superadmin_required
def view_all_tasks(request):
    tasks = Task.objects.all()
    return render(request, 'admin_panel/superadmin/tasks.html', {
        'tasks': tasks
    })




# from django.shortcuts import render
#
# # Create your views here.
#
# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework.permissions import IsAuthenticated
# from .models import Task



# from .serializers import TaskSerializer
# from users.api_permissions import IsAdminOrSuperAdmin
# from users.views import superadmin_required
#
# # from .views import superadmin_required
#
#
# class UserTaskListView(APIView):
#     permission_classes = [IsAuthenticated]
#
#     def get(self, request):
#         tasks = Task.objects.filter(assigned_to=request.user)
#         serializer = TaskSerializer(tasks, many=True)
#         return Response(serializer.data)
#
#
# from rest_framework.views import APIView
# from rest_framework.permissions import IsAuthenticated
# from rest_framework.response import Response
# from rest_framework import status
# from django.shortcuts import get_object_or_404
#
# from .models import Task
# from .serializers import TaskUpdateSerializer
#
# class TaskUpdateView(APIView):
#     permission_classes = [IsAuthenticated]
#
#     def put(self, request, id):
#         task = get_object_or_404(Task, id=id)
#
#         # 🔐 Ownership check
#         if task.assigned_to != request.user:
#             return Response(
#                 {"error": "You are not allowed to update this task."},
#                 status=status.HTTP_403_FORBIDDEN
#             )
#
#         serializer = TaskUpdateSerializer(
#             task,
#             data=request.data,
#             partial=True
#         )
#
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#
# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework.permissions import IsAuthenticated
# from rest_framework import status
# from django.shortcuts import get_object_or_404
#
# from .models import Task
# from .serializers import TaskReportSerializer
# # from users.permissions import IsAdminOrSuperAdmin
#
# class TaskReportView(APIView):
#     permission_classes = [IsAuthenticated, IsAdminOrSuperAdmin]
#
#     def get(self, request, id):
#         task = get_object_or_404(Task, id=id)
#
#         if task.status != 'COMPLETED':
#             return Response(
#                 {"error": "Task is not completed yet."},
#                 status=status.HTTP_400_BAD_REQUEST
#             )
#
#         serializer = TaskReportSerializer(task)
#         return Response(serializer.data)
#
#
# from .models import Task
#
# @superadmin_required
# def view_all_tasks(request):
#     tasks = Task.objects.all()
#     return render(request, 'admin_panel/superadmin/tasks.html', {
#         'tasks': tasks
#     })
#
#
#
#
