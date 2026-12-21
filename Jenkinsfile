pipeline {
    agent any

    environment {
        APP_NAME = 'sample-app'
        APP_PORT = '8000'
    }

    stages {
        stage('Checkout') {
            steps {
                echo "Checking out build #${BUILD_NUMBER} from ${GIT_URL ?: 'scm'}"
                checkout scm
            }
        }

        stage('Build') {
            steps {
                sh 'python3 --version && python3 -m py_compile app.py && echo BUILD_OK'
            }
        }

        stage('Test') {
            steps {
                sh 'python3 test_app.py'
            }
        }

        stage('Docker Build') {
            steps {
                sh "docker build -t ${APP_NAME}:${BUILD_NUMBER} ."
                sh "docker tag ${APP_NAME}:${BUILD_NUMBER} ${APP_NAME}:latest"
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker rm -f sample-app || true
                    docker run -d --name sample-app -p 8000:8000 sample-app:latest
                    sleep 2
                    curl -fs http://127.0.0.1:8000/
                    echo "DEPLOYED IT"
                '''
            }
        }
    }

    post {
        always {
            echo "Pipeline #${BUILD_NUMBER} finished: ${currentBuild.currentResult}"
        }
    }
}
