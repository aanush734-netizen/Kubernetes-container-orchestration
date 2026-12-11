# Kubernetes Container Orchestration using MicroK8s

## Project Overview

This project demonstrates container orchestration using Kubernetes (MicroK8s). A Python application is containerized using Docker, and Jenkins automates the Docker image build and push process to Docker Hub. The application is then deployed and managed using Kubernetes Deployments and Services.

## Project Objectives

- Containerize a Python application using Docker.
- Automate Docker image building and publishing using Jenkins.
- Store Docker images in Docker Hub.
- Deploy containerized applications using Kubernetes.
- Manage multiple application replicas using Deployments.
- Expose applications using Kubernetes Services.

## Technologies Used

- **Operating System:** Ubuntu (WSL)
- **Containerization:** Docker
- **CI/CD:** Jenkins
- **Container Registry:** Docker Hub
- **Orchestration:** Kubernetes (MicroK8s)
- **Programming Language:** Python
- **Configuration:** YAML
- **Version Control:** Git and GitHub

## Project Architecture

```text
Developer
   |
   v
GitHub Repository
   |
   v
Jenkins Pipeline
   |
   v
Build Docker Image
   |
   v
Push Image to Docker Hub
   |
   v
Kubernetes (MicroK8s)
   |
   v
Kubernetes Deployment
   |
   v
Application Pods
   |
   v
Kubernetes Service
```

## Project Structure

```text
kubernetes-project/
|
├── app/
│   ├── app.py
│   └── Dockerfile
|
├── kubernetes/
│   ├── deployment.yaml
│   └── service.yaml
|
├── Jenkinsfile
└── README.md
```

## Application Details

The Python application continuously displays a welcome message and the container hostname.

The application uses:
- Python `time` module to control execution intervals.
- Python `socket` module to retrieve the container hostname.

## Docker Configuration

The Dockerfile uses Python 3.12 Slim as its base image, copies the application into the container, and starts the Python application.

Build the Docker image manually for local testing:

```bash
docker build -t kubernetes-python-app:v1 ./app
```

Run the container:

```bash
docker run --rm kubernetes-python-app:v1
```

## Jenkins CI/CD Pipeline

The Jenkinsfile automates the following stages:

1. **Checkout:** Retrieves the project source code from GitHub.
2. **Build Docker Image:** Builds the Python application Docker image.
3. **Push to Docker Hub:** Authenticates using Jenkins credentials and pushes the image to Docker Hub.

Docker Hub credentials are stored securely in Jenkins using the credentials ID `dockerhub`.

## Kubernetes Deployment

The Kubernetes Deployment manifest defines the application image and maintains two replicas.

The Kubernetes Service manifest uses NodePort to provide network access to the application Pods.

### Deploy the application

```bash
microk8s kubectl apply -f kubernetes/deployment.yaml
```

```bash
microk8s kubectl apply -f kubernetes/service.yaml
```

### Verify deployments

```bash
microk8s kubectl get deployments
```

### Verify Pods

```bash
microk8s kubectl get pods
```

### Verify Services

```bash
microk8s kubectl get services
```

### Check application logs

```bash
microk8s kubectl logs -l app=python-app
```

### Scale the application

```bash
microk8s kubectl scale deployment python-app-deployment --replicas=3
```

Verify the replica count:

```bash
microk8s kubectl get pods
```

## Key Learnings

- Built and containerized a Python application using Docker.
- Automated Docker image building and publishing using Jenkins.
- Integrated GitHub source code with Jenkins.
- Managed Docker images using Docker Hub.
- Created Kubernetes Deployment and Service YAML manifests.
- Deployed and managed application replicas using MicroK8s.
- Practiced Kubernetes application management and troubleshooting.

## Conclusion

This project demonstrates a practical DevOps workflow by integrating GitHub, Jenkins, Docker, Docker Hub, and Kubernetes. It provides hands-on experience with CI/CD automation, containerization, and container orchestration.
