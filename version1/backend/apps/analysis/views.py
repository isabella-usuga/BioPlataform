"""Views for executing and retrieving biological sequence analyses."""
from django.utils import timezone
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions
from apps.sequences.models import Sequence
from .models import AnalysisResult
from .serializers import AnalysisSerializer
from . import bioengine


class ExecuteView(APIView):
    """Execute a biological analysis on a given sequence."""

    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *_args, **_kwargs):
        """Run the requested analysis type and store the result."""
        data = request.data
        seq_text = data.get('sequence')
        seq_id = data.get('sequence_id')
        atype = data.get('type')
        frame = int(data.get('frame', 0))
        ref_id = data.get('reference_sequence_id')

        if seq_id:
            seq_obj = Sequence.objects.filter(id=seq_id, user=request.user).first() # pylint: disable=no-member
            if not seq_obj:
                return Response({'error': 'Secuencia no encontrada'}, 404)
            seq_text = seq_obj.sequence

        if not seq_text:
            return Response({'error': 'Secuencia requerida'}, 400)

        try:
            res = self._run_analysis(atype, seq_text, frame, ref_id, request.user)
        except ValueError as e:
            return Response({'error': str(e)}, 400)
        except Exception as e:  # pylint: disable=broad-except
            return Response({'error': str(e)}, 500)

        result = AnalysisResult.objects.create(user=request.user, type=atype, result_data=res) # pylint: disable=no-member
        request.user.last_analysis = timezone.now()
        request.user.save()
        return Response({
            'id': result.id,
            'type': result.type,
            'data': res,
            'created': result.created_at,
        }, 201)

    def _run_analysis(self, atype, seq_text, frame, ref_id, user):
        """Dispatch to the appropriate bioengine function."""
        if atype == 'translation':
            return bioengine.translate(seq_text, frame)
        if atype == 'stop_codons':
            return bioengine.stop_codons(seq_text)
        if atype == 'complement':
            return bioengine.complement(seq_text)
        if atype == 'gc_content':
            return bioengine.gc_content(seq_text)
        if atype == 'mutational':
            if not ref_id:
                raise ValueError('ID referencia requerido')
            ref = Sequence.objects.filter(id=ref_id, user=user).first() # pylint: disable=no-member
            if not ref:
                raise ValueError('Referencia no encontrada')
            return bioengine.mutational(ref.sequence, seq_text)
        raise ValueError('Tipo inválido')


class HistoryView(APIView):
    """Return the analysis history for the authenticated user."""

    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, *_args, **_kwargs):
        """Return the 50 most recent analyses for the current user."""
        queryset = AnalysisResult.objects.filter(user=request.user).order_by('-created_at')[:50] # pylint: disable=no-member
        return Response(AnalysisSerializer(queryset, many=True).data)
