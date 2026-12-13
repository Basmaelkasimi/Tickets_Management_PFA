pipeline {
    agent none

    options {
        skipDefaultCheckout()
        disableConcurrentBuilds()
    }

    environment {
        IMAGE_NAME = 'basmaelkasimi/tickets-app'
        IMAGE_TAG = "${BUILD_NUMBER}"
    }

    stages {

        stage('Integration continue') {
            agent {
                label 'python'
            }

            stages {
                stage('Checkout') {
                    steps {
                        checkout scm
                    }
                }

                stage('Installation dependances') {
                    steps {
                        sh '''
                            python3 -m venv .venv
                            .venv/bin/python -m pip install -r requirements.txt
                            .venv/bin/python -m pip install -r requirements-dev.txt
                        '''
                    }
                }

                stage('Tests automatises') {
                    steps {
                        sh '''
                            .venv/bin/python -m pytest tests/ -v --junitxml=reports/pytest.xml
                        '''
                    }

                    post {
                        always {
                            junit 'reports/pytest.xml'
                        }
                    }
                }
            }
        }

        stage('Docker Build') {
            agent {
                label 'docker'
            }

            steps {
                checkout scm

                sh '''
                    docker version
                    docker build -t "$IMAGE_NAME:$IMAGE_TAG" .
                    docker images "$IMAGE_NAME"
                '''
            }
        }

        stage('Docker Push') {
            agent {
                label 'docker'
            }

            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_TOKEN'
                    )
                ]) {
                    sh '''
                        set +x
                        export DOCKER_CONFIG="$(mktemp -d)"
                        trap 'rm -rf "$DOCKER_CONFIG"' EXIT

                        printf '%s' "$DOCKER_TOKEN" | docker login \
                            -u "$DOCKER_USER" --password-stdin

                        docker push "$IMAGE_NAME:$IMAGE_TAG"

                        docker logout
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'Pipeline execute avec succes'
        }

        failure {
            echo 'Echec du pipeline'
        }
    }
}