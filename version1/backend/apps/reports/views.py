"""Views for admin dashboard and user activity reports."""
from django.db.models import Count
from rest_framework.views import APIView
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.response import Response
from apps.users.models import User
from apps.sequences.models import Sequence, Project
from apps.analysis.models import AnalysisResult


class DashboardView(APIView):
    """Admin dashboard with global usage statistics."""

    permission_classes = [IsAdminUser]

    def get(self, _request):
        """Return aggregated stats for users, sequences, and analyses."""
        return Response({
            'users': User.objects.count(),
            'active_users': User.objects.filter(is_active=True).count(),
            'sequences': Sequence.objects.count(), # pylint: disable=no-member
            'projects': Project.objects.count(), # pylint: disable=no-member
            'analyses_by_type': list(
                AnalysisResult.objects.values('type') # pylint: disable=no-member
                .annotate(c=Count('id'))
                .order_by('-c')
            ),
            'recent_activity': list(
                AnalysisResult.objects # pylint: disable=no-member
                .select_related('user')
                .order_by('-created_at')
                .values('user__email', 'type', 'created_at')[:20]
            ),
        })


class UserReportView(APIView):
    """Report view for the authenticated user's own activity."""

    permission_classes = [IsAuthenticated]

    def get(self, request):
        """Return the current user's sequence, project, and analysis counts."""
        user = request.user
        return Response({
            'sequences': user.sequences.count(),
            'projects': user.projects.count(),
            'analyses': user.results.count(),
            'by_type': list(user.results.values('type').annotate(c=Count('id'))),
        })
