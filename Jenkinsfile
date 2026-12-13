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

                echo "$DOCKER_TOKEN" | docker login \
                    -u "$DOCKER_USER" --password-stdin

                docker push "$IMAGE_NAME:$IMAGE_TAG"

                docker logout
            '''
        }
    }
}