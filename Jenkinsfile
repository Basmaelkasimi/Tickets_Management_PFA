pipeline {
    agent any

    stages {
        stage('Verification du code') {
            steps {
                echo 'Code source recupere depuis GitHub'
                sh 'pwd'
                sh 'ls -la'
                sh 'git rev-parse --short HEAD'
            }
        }
    }
}