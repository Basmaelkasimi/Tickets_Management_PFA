pipeline {
    agent {
        label 'python'
    }

    stages {
        stage('Verification environnement') {
            steps {
                sh 'whoami'
                sh 'hostname'
                sh 'pwd'
                sh 'python3 --version'
                sh 'python3 -m pip --version'
                sh 'git --version'
            }
        }

        stage('Installation dependances') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/python -m pip install -r requirements.txt
                '''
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