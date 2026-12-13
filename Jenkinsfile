pipeline {
    agent {
        label 'python'
    }

    stages {

        stage('Verification environnement') {
            steps {
                sh 'python3 --version'
                sh 'git --version'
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

    post {
        success {
            echo 'Pipeline CI execute avec succes'
        }

        failure {
            echo 'Echec du pipeline CI'
        }
    }
}
