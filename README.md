# Streamlit Text-to-Speech App

A robust Text-to-Speech (TTS) application built with **Streamlit** and **ElevenLabs API**, designed to be containerized and run on Kubernetes.

> [!NOTE]
> **Educational Use Only**: This project is intended as an example for university purposes and demonstration of Kubernetes concepts.

## Prerequisites

Before running this application, ensure you have the following installed and configured:

1.  **Docker**: To build the application container.
2.  **Kubectl**: The command-line tool for interacting with Kubernetes clusters.
3.  **Kubernetes Cluster**: You can use **Docker Desktop** with Kubernetes enabled(kubeadm), Minikube, or any other cluster.
4.  **ElevenLabs API Key**: Sign up at [ElevenLabs](https://elevenlabs.io/) to get your key.

## Setup & Running on Kubernetes

Follow these steps to deploy the application to your local Kubernetes cluster.

### 1. Build the Docker Image
First, build the Docker image locally so your Kubernetes cluster can use it.
```bash
docker build -t tts-app .
```
> **Note**: This image does *not* contain your API key if you comment out the .env in the .dockerignore. It is safe to build, but won't run correctly without the secret injected at runtime.

### 2. Create the Kubernetes Secret
Your API key is sensitive information. We will use a Kubernetes Secret to manage it securely.

Run the following command (replace `your_actual_api_key_here` with your real key):
```bash
kubectl create secret generic tts-secret --from-literal=ELEVEN_LABS_API_KEY=your_actual_api_key_here
```

### 3. Deploy the Application
Apply the deployment and service configurations to your cluster.
```bash
kubectl apply -f tts-app-deployment.yaml
kubectl apply -f tts-app-service.yaml
```

### 4. Access the App
Check the status of your pods to ensure they are running:
```bash
kubectl get pods
```

Once running, the service is exposed via a LoadBalancer (or NodePort/ClusterIP depending on your local K8s setup). For Docker Desktop:
- Open your browser to: `http://localhost:8501`

## Project Structure
- `app.py`: Main Streamlit application with TTS logic.
- `Dockerfile`: Instructions to build the Python environment.
- `tts-app-deployment.yaml`: Kubernetes Deployment configuration (3 replicas).
- `tts-app-service.yaml`: Kubernetes Service configuration to expose the app.
- `.env.example`: Template for local development (not used in K8s).

## Local Development (No Docker/K8s)
If you just want to run it locally with Python:
1.  Create a virtual environment: `python -m venv venv`
2.  Activate it: `source venv/bin/activate`
3.  Install dependencies: `pip install -r requirements.txt`
4.  Copy `.env.example` to `.env` and add your key.
5.  Run: `streamlit run app.py`

## ElevenLabs API Key
You can get your API key from [ElevenLabs](https://elevenlabs.io/).
Keep in mind that you will need to configure your API key to generate voices and also be able to select the voice you want to use.