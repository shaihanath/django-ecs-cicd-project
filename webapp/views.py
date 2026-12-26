
from django.http import HttpResponse

def home(request):
    return HttpResponse("""
        <h1>Welcome to My NEW Django Application!</h1>
        <h2>Production-Ready Django Deployment on AWS</h2>
        <p>Application successfully running locally.</p>
        <p>Next: Docker, AWS ECR and AWS ECS.</p>
    """)


# Create your views here.
