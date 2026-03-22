from rest_framework.decorators import api_view
from rest_framework.response import Response
from .services import fetch_jobs, create_candidate, fetch_applications
from .serializers import CandidateSerializer


# ------------------------
# GET /jobs
# ------------------------
@api_view(['GET'])
def get_jobs(request):
    jobs = fetch_jobs()
    return Response(jobs)


# ------------------------
# POST /candidates
# ------------------------
@api_view(['POST'])
def add_candidate(request):
    serializer = CandidateSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(serializer.errors, status=400)

    data = serializer.validated_data
    result = create_candidate(data)

    return Response(result)


# ------------------------
# GET /applications
# ------------------------
@api_view(['GET'])
def get_applications(request):
    job_id = request.GET.get("job_id")

    if not job_id:
        return Response({"error": "job_id required"}, status=400)

    data = fetch_applications(job_id)
    return Response(data)