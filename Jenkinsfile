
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

        stage('Test AWS Authentication') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'aws-ecr-credentials',
                    usernameVariable: 'AWS_ACCESS_KEY_ID',
                    passwordVariable: 'AWS_SECRET_ACCESS_KEY'
                )]) {
                    sh '''
                        export AWS_DEFAULT_REGION=ap-southeast-2
                        aws sts get-caller-identity
                    '''
                }
            }
        }
        stage('Push Image to ECR') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'aws-ecr-credentials',
                    usernameVariable: 'AWS_ACCESS_KEY_ID',
                    passwordVariable: 'AWS_SECRET_ACCESS_KEY'
                )]) {
                    sh '''
                        export AWS_DEFAULT_REGION=ap-southeast-2

                        ECR_URI=026910960949.dkr.ecr.ap-southeast-2.amazonaws.com/two-tier-flask-devops

                        aws ecr get-login-password --region $AWS_DEFAULT_REGION | docker login --username AWS --password-stdin 026910960949.dkr.ecr.ap-southeast-2.amazonaws.com

                        docker tag two-tier-flask-app:${BUILD_NUMBER} $ECR_URI:${BUILD_NUMBER}

                        docker push $ECR_URI:${BUILD_NUMBER}
                    '''
                }
            }
        }
        
    }
}
