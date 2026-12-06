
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
        stage('Deploy to EC2') {
            steps {
                echo 'Deploying Flask application to EC2'

                withCredentials([sshUserPrivateKey(
                    credentialsId: 'ec2-ssh-credentials',
                    keyFileVariable: 'SSH_KEY',
                    usernameVariable: 'SSH_USER'
                )]) {
                    sh '''
                        EC2_HOST=15.135.76.222
                        ECR_REGISTRY=026910960949.dkr.ecr.ap-southeast-2.amazonaws.com

                        mkdir -p ~/.ssh
                        chmod 700 ~/.ssh
                        ssh-keyscan -H "$EC2_HOST" >> ~/.ssh/known_hosts

                        ssh -i "$SSH_KEY" "$SSH_USER@$EC2_HOST" "
                            aws ecr get-login-password --region ap-southeast-2 | sudo docker login --username AWS --password-stdin $ECR_REGISTRY &&
                            cd /home/ubuntu/two-tier-flask-deploy &&
                            sudo env IMAGE_TAG=$BUILD_NUMBER docker compose pull web &&
                            sudo env IMAGE_TAG=$BUILD_NUMBER docker compose up -d
                        "
                    '''
                }
            }
        }
    }
}
