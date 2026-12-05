pipeline {
    agent { label 'python-agent' }
    options { skipDefaultCheckout(); disableConcurrentBuilds() }
    environment {
        IMAGE_REPO = 'loksaieta/python-webapp'
        KUBE_NAMESPACE = 'default'
    }
    stages {
        stage('SCM Checkout') {
            steps { deleteDir(); checkout scm; sh 'hostname; pwd; git rev-parse HEAD' }
        }
        stage('Python Build and Test') {
            steps {
                sh '''python3 -m venv .venv
                .venv/bin/python -m pip install -r requirements-dev.txt
                .venv/bin/python -m compileall app.py
                .venv/bin/python -m pytest -v --junitxml=test-results.xml'''
            }
            post { always { junit 'test-results.xml' } }
        }
        stage('Docker Build') {
            steps { sh 'docker build -t "$IMAGE_REPO:$BUILD_NUMBER" .' }
        }
        stage('Docker Push') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub-credentials', usernameVariable: 'DOCKER_USER', passwordVariable: 'DOCKER_TOKEN')]) {
                    sh '''set +x
                    export DOCKER_CONFIG=$(mktemp -d)
                    trap 'rm -rf "$DOCKER_CONFIG"' EXIT
                    printf '%s' "$DOCKER_TOKEN" | docker login -u "$DOCKER_USER" --password-stdin
                    docker push "$IMAGE_REPO:$BUILD_NUMBER"'''
                }
            }
        }
        stage('Deploy to Kubernetes') {
            steps {
                withCredentials([file(credentialsId: 'kubeconfig', variable: 'KUBECONFIG')]) {
                    sh '''sed -e "s|__IMAGE__|$IMAGE_REPO:$BUILD_NUMBER|g" -e "s|__VERSION__|$BUILD_NUMBER|g" kubedeploy.yaml | kubectl -n "$KUBE_NAMESPACE" apply -f -
                    kubectl -n "$KUBE_NAMESPACE" rollout status deployment/python-webapp --timeout=180s
                    kubectl -n "$KUBE_NAMESPACE" get pods,svc -l app=python-webapp'''
                }
            }
        }
    }
}
