🚀 Improving Deployment Speed and Reducing Production Issues with DevOps Practices
👨‍💻 Author: Harsha C P

Issued by: IBM CEP
Mentor: Jagadisha Bhat — Country Manager, IBM Technology Expert Labs, IS
📜 View IBM Certification :- https://qr.me-qr.com/mobile/pdf/4ace7d95-eb3a-4cab-a4c6-bea81af364cd

🧠 Project Overview

This project demonstrates the implementation of DevOps practices to enhance deployment speed and reduce production issues.
By using tools like VS Code, Docker, Git, GitHub, and CI/CD pipelines, the application achieves automated testing, seamless containerization, and efficient deployment workflows.

🧰 Tools & Technologies

🧩 VS Code – Code editing and container integration

🐳 Docker – Containerization for consistent environments

🧪 Pytest – Unit testing automation

⚙️ Git & GitHub – Version control and remote repository

🚀 CI/CD Pipelines – Continuous integration and delivery

🐍 Python (3.9/3.12) – Application backend

🗂️ Project Structure
devopsapp/
│
├── app/
│   ├── __init__.py
│   ├── app.py
│   ├── test_app.py
│
├── config/
│   └── config.json
│
├── etc/docker/
│   └── daemon.json
│
├── scripts/
│   └── deploy.py
│
├── Dockerfile
├── docker-compose.yml
├── .gitlab-ci.yml
├── requirements.txt
├── README.md
└── venv/

⚙️ Running Procedure
Step 1: Clone the Repository
git clone https://github.com/<your-username>/devopsapp.git
cd devopsapp

Step 2: Set Up Virtual Environment
python3 -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows

Step 3: Install Dependencies
pip install -r requirements.txt

Step 4: Run Tests with Pytest
pytest app/test_app.py


🖼️ Screenshot:
Below shows successful test results — ensuring the application runs correctly before containerization.


Step 5: Build Docker Image
docker build -t devops_app .


🖼️ Screenshot:
Docker builds successfully from the Dockerfile — installing dependencies and creating the image.


Step 6: Run Docker Container
docker run -d -p 5000:5000 devops_app


🖼️ Screenshot:
Container running in Docker Desktop, confirming successful image deployment.


Step 7: Verify the Application

Visit
👉 http://localhost:5000
to confirm that the application is running inside the Docker container.

Step 8: Push Code to GitHub
git init
git add .
git commit -m "Initial commit - DevOps Project"
git branch -M main
git remote add origin https://github.com/<your-username>/devopsapp.git
git push -u origin main

🧱 Dockerfile Configuration

Here’s the key Dockerfile used for containerization:

# Use the official Python image
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install Gunicorn
RUN pip install gunicorn

# Copy application code
COPY . .

# Expose port
EXPOSE 5000

# Run application with Gunicorn
CMD ["gunicorn", "app:app", "-b", "0.0.0.0:5000"]





🧩 Output Summary

✅ Pytest Passed: Code tested successfully.

🐳 Docker Image Built: Application containerized.

🚀 Container Running: Verified in Docker Desktop.

🔁 Version Control: Managed via Git & GitHub.

⚡ Ready for CI/CD Integration: Deployable to any environment.

🧾 IBM Certification

This project is recognized under the IBM CEP program for successfully implementing DevOps automation practices.

📄 Certification Link:
🔗 View IBM Certificate https://qr.me-qr.com/mobile/pdf/4ace7d95-eb3a-4cab-a4c6-bea81af364cd

📜 Summary

This project showcases a complete DevOps pipeline workflow — from development and testing to containerization and deployment.
It emphasizes automation, collaboration, and reliability using modern DevOps tools, aligning with IBM’s best practices in technology innovation.
