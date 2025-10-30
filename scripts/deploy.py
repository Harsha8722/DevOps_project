# scripts/deploy.py
import subprocess

def deploy():
    print("Starting deployment...")

    # Build Docker image (assumes Docker is installed)
    subprocess.run(["docker", "build", "-t", "devopsapp", "."])

    # Run the app in a Docker container
    subprocess.run(["docker", "run", "-d", "-p", "5000:5000", "devopsapp"])

    print("Deployment completed.")

if __name__ == "__main__":
    deploy()
