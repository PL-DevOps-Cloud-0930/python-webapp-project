pipeline {
    agent { label 'slave1' }

    environment {
        DOCKERHUB_CREDENTIALS = credentials('dockerloginid')
        IMAGE_NAME = 'loksaieta/python-webapp'
        IMAGE_TAG = "${BUILD_NUMBER}"
    }

    stages {
        stage('SCM_Checkout') {
            steps {
                echo 'Perform SCM Check out'
                git branch: 'main',
                    url: 'https://github.com/PL-DevOps-Cloud-0930/python-webapp-project.git'
            }
        }

        stage('Application Build') {
            steps {
                echo 'Perform Python Application Build'

                sh '''
                    python3 --version

                    python3 -m venv .venv

                    .venv/bin/python -m pip install -r requirements-dev.txt

                    .venv/bin/python -m pip check

                    .venv/bin/python -m compileall app.py

                    .venv/bin/python -m pytest -v
                '''
            }
        }

        stage('Application Image Build') {
            steps {
                sh 'docker build -t "$IMAGE_NAME:$IMAGE_TAG" .'
            }
        }

        stage('Login2DockerHub') {
            steps {
                sh '''
                    printf '%s' "$DOCKERHUB_CREDENTIALS_PSW" | \
                    docker login -u "$DOCKERHUB_CREDENTIALS_USR" --password-stdin
                '''
            }
        }

        stage('Publish_to_Docker_Registry') {
            steps {
                sh 'docker push "$IMAGE_NAME:$IMAGE_TAG"'
            }
        }
		stage('Deploy to Kubernetes') {
			steps {
				sh '''
					sed -i "s|__IMAGE__|$IMAGE_NAME:$IMAGE_TAG|g;
							s|__VERSION__|$IMAGE_TAG|g" kubedeploy.yaml
				'''				
              script{
				sshPublisher(publishers: [sshPublisherDesc(configName: 'PL_Kubernetes_Master', transfers: [sshTransfer(cleanRemote: false, excludes: '', execCommand: 'kubectl apply -f kubedeploy.yaml', execTimeout: 120000, flatten: false, makeEmptyDirs: false, noDefaultExcludes: false, patternSeparator: '[, ]+', remoteDirectory: '.', remoteDirectorySDF: false, removePrefix: '', sourceFiles: '*.yaml')], usePromotionTimestamp: false, useWorkspaceInPromotion: false, verbose: false)])
			  }				
			}
		}
    }
}