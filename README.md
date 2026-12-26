# Django on AWS: Containerized Deployment with ECS, ECR and GitHub Actions

A Django application containerized with Docker and deployed to Amazon ECS. Every push to `main` builds a new image and deploys it through GitHub Actions.

## Architecture

```mermaid
flowchart LR
    A[Push to main] --> B[GitHub Actions]
    B --> C[Build Docker image]
    C --> D[Amazon ECR]
    D --> E[New ECS task definition revision]
    E --> F[ECS service update]
```

## How users reach the app

```mermaid
flowchart LR
    U[User browser] -->|HTTP, port 8000| S[Security group]
    S --> T[Fargate task: Gunicorn and Django]
    T --> L[CloudWatch Logs]
```

## AWS setup

- **Amazon ECR:** private repository `django-ecs-app`, with images tagged by commit SHA
- **Amazon ECS:** service `django-ecs-service` (replica) in `django-ecs-cluster`, running on Fargate
- **Access:** through the task's public IP on port 8000, which can change after a deployment
- **Security group:** inbound TCP 8000 open to `0.0.0.0/0`
- **Logs:** container logs are viewed from the task's Logs tab

## Technology stack

| Area | Technology |
|---|---|
| Application | Python 3.14, Django, Gunicorn |
| Containerization | Docker |
| CI/CD | GitHub Actions |
| Container registry | Amazon ECR |
| Orchestration | Amazon ECS on AWS Fargate |
| Networking | VPC security group |
| Logging | Amazon CloudWatch Logs |
| Access management | AWS IAM |

## Key features

- Multi-stage Docker build
- Container runs as a non-root user
- Images tagged with the commit SHA, so each version is traceable
- Pipeline waits for the ECS service to become stable

## Pipeline

1. Check out the code and configure AWS credentials
2. Log in to Amazon ECR
3. Build the image, tag it with the commit SHA and push it
4. Register a new task definition revision with that image
5. Update the ECS service and wait until it is stable

## Project structure

```
.
├── .github/workflows/docker-build.yml   # CI/CD pipeline
├── myproject/                           # Django settings and URLs
├── webapp/                              # Application code
├── Dockerfile
├── requirements.txt
└── manage.py
```

## Run locally

```bash
git clone https://github.com/shaihanath/django-ecs-cicd-project.git
cd django-ecs-cicd-project
docker build -t django-ecs-app .
docker run -p 8000:8000 django-ecs-app
```

Open http://localhost:8000

## Deploy to your own AWS account

The pipeline expects these resources to exist in `ap-southeast-2`:

| Resource | Name |
|---|---|
| ECR repository | `django-ecs-app` |
| ECS cluster | `django-ecs-cluster` |
| ECS service | `django-ecs-service` |
| Task definition | `django-ecs-task` |
| Container | `django-app` |

Add `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` as GitHub Actions repository secrets, replace the AWS account ID in the workflow's `IMAGE_URI`, then push to `main`.

Set `DJANGO_SECRET_KEY` in the ECS task definition.

## Troubleshooting

If a deployment fails, check:

- The GitHub Actions run logs
- ECS service events and the stopped task's reason
- The IAM permissions of the access keys and the task execution role

## Future improvements

- Add an Application Load Balancer with HTTPS for a stable address
- Use GitHub OIDC instead of long-lived AWS access keys
- Restrict `ALLOWED_HOSTS`
- Add automated tests to the pipeline

## Author

Shaihanath Khadheeja · [LinkedIn](https://www.linkedin.com/in/shaihanathkhadheeja/)
