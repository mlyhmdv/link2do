from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Opportunity
from .serializers import AnalyzeRequestSerializer, OpportunitySerializer
from .services.analyzer import analyze_link_or_text


class OpportunityListCreateView(generics.ListCreateAPIView):
    serializer_class = OpportunitySerializer

    def get_queryset(self):
        return Opportunity.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class OpportunityDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = OpportunitySerializer

    def get_queryset(self):
        return Opportunity.objects.filter(user=self.request.user)


class AnalyzeOpportunityView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = AnalyzeRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        result = analyze_link_or_text(serializer.validated_data['linkOrText'])
        return Response(result, status=status.HTTP_200_OK)
