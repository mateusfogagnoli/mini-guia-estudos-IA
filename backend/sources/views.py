from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Source
from .serializers import SourceSerializer

class SourceListView(APIView):
    def get(self, request):
        sources = Source.objects.all()
        topic_id = request.query_params.get('topic_id')
        if topic_id:
            sources = sources.filter(topic_id=int(topic_id))
        serializer = SourceSerializer(sources, many=True)
        return Response(serializer.data)

class SourceDetailView(APIView):
    def get(self, request, pk):
        try:
            source = Source.objects.get(pk=pk)
        except Source.DoesNotExist:
            return Response({'error': 'Source not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = SourceSerializer(source)
        return Response(serializer.data)
