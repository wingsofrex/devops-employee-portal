
pipeline {
    agent any

    options {
        timestamps()
        skipDefaultCheckout(true)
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
                    echo "Checking project structure..."

                    test -f backend/app.py
                    test -f backend/requirements.txt
                    test -f Dockerfile
                    test -f compose.yaml

                    echo "Required project files are present."
                '''
            }
        }

        stage('Python Syntax Validation') {
            steps {
                sh '''
                    echo "Checking Python syntax..."
                    python3 -m compileall -q backend
                    echo "Python syntax validation passed."
                '''
            }
        }
    }

    post {
        success {
            echo 'CI pipeline completed successfully.'
        }

        failure {
            echo 'CI pipeline failed. Check the console output.'
        }

        always {
            echo 'Pipeline execution finished.'
        }
    }
}
