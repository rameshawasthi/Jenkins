pipeline {
    agent any
    options {
        skipDefaultCheckout(true)
        disableConcurrentBuilds()
    }
    parameters {
        booleanParam(name: 'PUBLISH_IMAGE', defaultValue: false, description: 'Explicitly publish the tested lab image to Docker Hub')
    }
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Validate source') {
            steps { sh 'python3 -m unittest discover -s tests -v' }
        }
        stage('Build image') {
            steps { sh 'docker build -t "notes-app:$BUILD_NUMBER" .' }
        }
        stage('Smoke check') {
            steps { sh 'docker run --rm "notes-app:$BUILD_NUMBER" python manage.py check' }
        }
        stage('Publish image (opt-in)') {
            when { expression { return params.PUBLISH_IMAGE } }
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub', usernameVariable: 'REGISTRY_USER', passwordVariable: 'REGISTRY_PASSWORD')]) {
                    sh '''
                        set +x
                        set -eu
                        export DOCKER_CONFIG="$(mktemp -d)"
                        trap 'rm -rf "$DOCKER_CONFIG"' EXIT
                        printf '%s' "$REGISTRY_PASSWORD" | docker login --username "$REGISTRY_USER" --password-stdin
                        image="$REGISTRY_USER/notes-app:$BUILD_NUMBER"
                        docker tag "notes-app:$BUILD_NUMBER" "$image"
                        docker push "$image"
                    '''
                }
            }
        }
    }
    post {
        always {
            sh 'docker image rm "notes-app:$BUILD_NUMBER" >/dev/null 2>&1 || true'
        }
    }
}
