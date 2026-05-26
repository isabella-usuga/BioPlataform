"""Views for managing biological sequence projects and uploads."""
import re
from rest_framework import generics, permissions
from rest_framework.response import Response
from .models import Project, Sequence
from .serializers import ProjectSerializer, SequenceSerializer


class ProjectView(generics.ListCreateAPIView):
    """List and create projects for the authenticated user."""

    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """Return projects belonging to the current user."""
        return Project.objects.filter(user=self.request.user) # pylint: disable=no-member

    def perform_create(self, serializer):
        """Save the project with the current user as owner."""
        serializer.save(user=self.request.user)


class SequenceView(generics.ListCreateAPIView):
    """List and create sequences for the authenticated user."""

    serializer_class = SequenceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """Return sequences belonging to the current user."""
        return Sequence.objects.filter(user=self.request.user) # pylint: disable=no-member

    def perform_create(self, serializer):
        """Save the sequence with the current user as owner."""
        serializer.save(user=self.request.user)


class UploadView(generics.GenericAPIView):
    """Handle FASTA or plain-text sequence file uploads."""

    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *_args, **_kwargs):
        """Parse and save sequences from an uploaded file."""
        file = request.FILES.get('file')
        if not file:
            return Response({'error': 'Archivo requerido'}, 400)

        content = file.read().decode('utf-8')
        seq_type = request.data.get('type', 'DNA')
        proj_id = request.data.get('project_id')
        project = (
            Project.objects.filter(id=proj_id, user=request.user).first() # pylint: disable=no-member
            if proj_id else None
        )

        created = []
        if '>' in content:
            for part in re.split(r'\n(?=>)', content.strip()):
                lines = part.strip().split('\n')
                if lines[0].startswith('>'):
                    name = lines[0][1:].split()[0]
                else:
                    name = f'seq_{len(created) + 1}'
                seq = ''.join(lines[1:]).upper().replace(' ', '')
                if seq:
                    created.append(Sequence.objects.create(
                        name=name,
                        sequence_type=seq_type,
                        sequence=seq,
                        user=request.user,
                        project=project,
                    ))
        else:
            seq = content.upper().replace('\n', '').replace(' ', '')
            if seq:
                created.append(Sequence.objects.create( # pylint: disable=no-member
                    name=file.name,
                    sequence_type=seq_type,
                    sequence=seq,
                    user=request.user,
                    project=project,
                ))

        return Response({
            'message': f'{len(created)} secuencias cargadas',
            'sequences': SequenceSerializer(created, many=True).data,
        }, 201)
