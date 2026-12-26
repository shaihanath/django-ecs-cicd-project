from django.http import HttpResponse


def home(request):
    return HttpResponse("""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Django on AWS ECS</title>
        <style>
            body { font-family: Arial, sans-serif; background: #f4f6f8;
                   color: #1f2933; margin: 0; padding: 40px 16px; }
            main { max-width: 640px; margin: auto; background: #fff;
                   padding: 32px; border-radius: 8px; }
            h1 { margin-top: 0; }
            a { color: #0b66c2; }
        </style>
    </head>
    <body>
        <main>
            <h1>Django on AWS ECS</h1>
            <p>A containerized Django application deployed through a
               CI/CD pipeline.</p>
            <h2>Deployment flow</h2>
            <ol>
                <li>Code is pushed to GitHub</li>
                <li>GitHub Actions builds a Docker image</li>
                <li>The image is pushed to Amazon ECR</li>
                <li>Amazon ECS deploys the new version</li>
            </ol>
            <p><a href="https://github.com/shaihanath/django-ecs-cicd-project">View the source on GitHub</a></p>
        </main>
    </body>
    </html>
    """)
