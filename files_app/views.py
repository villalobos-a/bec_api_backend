from rest_framework.views import APIView
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from validations.models import Validation
from .extractors.rfc_extractor import extract_rfc_from_pdf

class ValidationFileUploadView(APIView):

    parser_classes = [MultiPartParser, FormParser]

    def post(self, request, id):

        obj = get_object_or_404(
            Validation,
            id=id,
            created_by=request.user
        )

        file = request.FILES.get("file")

        if not file:
            return Response({"error": "No file provided"}, status=400)

        if file.content_type != "application/pdf":
            return Response({"error": "Only PDF allowed"}, status=400)

        obj.file.save(file.name, file)

        try:
            rfc = extract_rfc_from_pdf(obj.file.path)

            obj.status = Validation.Status.PROCESSED
            obj.extracted_key = "RFC"
            obj.extracted_value = rfc
            obj.save()

            return Response({
                "validation_id": obj.id,
                "status": obj.status,
                "extracted_key": obj.extracted_key,
                "extracted_value": obj.extracted_value
            })

        except Exception:
            obj.status = Validation.Status.ERROR
            obj.save()

            return Response({
                "error": "RFC not found"
            }, status=422)