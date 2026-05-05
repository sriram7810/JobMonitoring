from django.shortcuts import render

from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils.timezone import now
from datetime import timedelta

from .models import Job
from .serializers import JobSerializer

class JobViewSet(viewsets.ModelViewSet):
    queryset = Job.objects.all().order_by('-date')
    serializer_class = JobSerializer

    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['role', 'company']
    ordering_fields = ['date']

    def get_queryset(self):
        queryset = Job.objects.all()
        filter_type = self.request.query_params.get('filter')

        if filter_type == 'Flagged':
            queryset = queryset.filter(is_flagged=True)

        elif filter_type in ['Approved', 'Rejected', 'Posted', 'Updated']:
            queryset = queryset.filter(status=filter_type)

        elif filter_type == '1 Day':
            queryset = queryset.filter(date__gte=now() - timedelta(days=1))

        elif filter_type == '1 Week':
            queryset = queryset.filter(date__gte=now() - timedelta(days=7))

        elif filter_type == '1 Month':
            queryset = queryset.filter(date__gte=now() - timedelta(days=30))

        elif filter_type == '1 Year':
            queryset = queryset.filter(date__gte=now() - timedelta(days=365))

        return queryset.order_by('-date')

    # --- CUSTOM ACTIONS ---

    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        job = self.get_object()
        job.status = 'Approved'
        job.save()
        return Response({'status': 'approved'})

    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        job = self.get_object()
        job.status = 'Rejected'
        job.save()
        return Response({'status': 'rejected'})

    @action(detail=True, methods=['post'])
    def toggle_flag(self, request, pk=None):
        job = self.get_object()
        job.is_flagged = not job.is_flagged
        job.save()
        return Response({'is_flagged': job.is_flagged})