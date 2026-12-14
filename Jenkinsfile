
pipeline {
    agent any

    options {
        timestamps()
        skipDefaultCheckout(true)
    }

    environment {
        AWS_REGION = 'ap-south-1'
        ECR_REPOSITORY = 'employee-portal'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Verify Project Files') {
            steps {
                sh '''
                    set -eu
                    test -f backend/app.py
                    test -f backend/requirements.txt
                    test -f Dockerfile
                    test -f compose.yaml
                    echo "Project files verified."
                '''
            }
        }

        stage('Python Syntax Validation') {
            steps {
                sh '''
                    set -eu
                    python3 -m compileall -q backend
                    echo "Python syntax validation passed."
                '''
            }
        }

        stage('Verify AWS Identity') {
            steps {
                sh '''
                    set -eu
                    aws sts get-caller-identity
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    set -eu

                    ACCOUNT_ID=$(aws sts get-caller-identity \
                        --query Account --output text)

                    REGISTRY="${ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com"
                    IMAGE_URI="${REGISTRY}/${ECR_REPOSITORY}"

                    docker build \
                        -t "${IMAGE_URI}:${BUILD_NUMBER}" \
                        -t "${IMAGE_URI}:latest" \
                        .

                    echo "Docker image built successfully."
                '''
            }
        }

        stage('Push Image to ECR') {
            steps {
                sh '''
                    set -eu

                    ACCOUNT_ID=$(aws sts get-caller-identity \
                        --query Account --output text)

                    REGISTRY="${ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com"
                    IMAGE_URI="${REGISTRY}/${ECR_REPOSITORY}"

                    aws ecr get-login-password \
                        --region "${AWS_REGION}" \
                        | docker login \
                            --username AWS \
                            --password-stdin "${REGISTRY}"

                    docker push "${IMAGE_URI}:${BUILD_NUMBER}"
                    docker push "${IMAGE_URI}:latest"

                    docker logout "${REGISTRY}"

                    echo "Docker images pushed successfully to ECR."
                '''
            }
        }
    }

    post {
        success {
            echo 'CI pipeline completed. Docker images pushed to ECR.'
        }

        failure {
            echo 'Pipeline failed. Check the Jenkins Console Output.'
        }

        always {
            echo 'Pipeline execution finished.'
        }
    }
}
