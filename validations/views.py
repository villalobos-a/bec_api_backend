from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .models import Validation
from .serializers import ValidationSerializer


class ValidationListCreateView(APIView):

    def post(self, request):
        serializer = ValidationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        obj = Validation.objects.create(
            title=serializer.validated_data["title"],
            created_by=request.user
        )

        return Response(
            ValidationSerializer(obj).data,
            status=status.HTTP_201_CREATED
        )

    def get(self, request):
        qs = Validation.objects.filter(created_by=request.user).order_by("-created_at")
        data = ValidationSerializer(qs, many=True).data
        return Response(data)


class ValidationDetailView(APIView):

    def get(self, request, id):
        obj = get_object_or_404(
            Validation,
            id=id,
            created_by=request.user
        )
        return Response(ValidationSerializer(obj).data)