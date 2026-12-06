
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
                    test -f app/app.py

                    echo "All required project files are present!"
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

