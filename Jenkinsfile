
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Starting CI pipeline'
                sh 'git rev-parse --short HEAD'
            }
        }

        stage('Validate Project Files') {
            steps {
                sh '''
                    test -f Dockerfile
                    test -f docker-compose.yml
                    test -f requirements.txt
                    test -f requirements-dev.txt
                    test -f app/app.py
                    test -f tests/test_app.py

                    echo "All required project files are present!"
                '''
            }
        }

        stage('Run Automated Tests') {
            steps {
                echo 'Running Flask application tests'

                sh '''
                    docker run --rm \
                    -v jenkins_home:/var/jenkins_home \
                    -w "$WORKSPACE" \
                    python:3.12-slim \
                    sh -c "pip install --no-cache-dir -r requirements-dev.txt && python -m pytest -v"
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Flask application Docker image'

                sh 'docker build -t two-tier-flask-app:${BUILD_NUMBER} .'

                echo 'Docker image built successfully!'
            }
        }
    }
}
