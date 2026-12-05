pipeline {
    agent { label 'ec2-docker-agent' }

    environment {
        DOCKERHUB_CREDENTIALS_ID = 'dockerhub-credentials'
        DOCKERHUB_USER = 'huzaifaaslam'
        IMAGE_NAME = 'cicd-build-predictor'
        IMAGE_TAG = "${env.BUILD_NUMBER}"
    }

    stages {
        stage('Build Docker Image') {
            steps {
                script {
                    sh """
                        docker build -t ${DOCKERHUB_USER}/${IMAGE_NAME}:${IMAGE_TAG} \\n                                     -t ${DOCKERHUB_USER}/${IMAGE_NAME}:latest \\n                                     -f Dockerfile .
                    """
                }
            }
        }

        stage('Push Docker Image') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: "${DOCKERHUB_CREDENTIALS_ID}",
                    usernameVariable: 'DH_USER',
                    passwordVariable: 'DH_PASS'
                )]) {
                    sh """
                        echo "\$DH_PASS" | docker login -u "\$DH_USER" --password-stdin
                        docker push ${DOCKERHUB_USER}/${IMAGE_NAME}:${IMAGE_TAG}
                        docker push ${DOCKERHUB_USER}/${IMAGE_NAME}:latest
                    """
                }
            }
        }

        stage('Deploy Application') {
            steps {
                script {
                    sh """
                        mkdir -p ./test/input ./test/output
                        if [ -f ./cicd_build_test_data.csv ]; then
                            cp -f ./cicd_build_test_data.csv ./test/input/cicd_build_test_data.csv
                        fi
                        export DOCKERHUB_USERNAME=${DOCKERHUB_USER}
                        export IMAGE_TAG=${IMAGE_TAG}
                        docker compose pull
                        docker compose up --force-recreate --exit-code-from cicd-build-predictor
                        COMPOSE_EXIT=\$?
                        docker compose down
                        exit \$COMPOSE_EXIT
                    """
                }
            }
        }
    }

    post {
        always {
            sh "docker logout || true"
        }
        success {
            echo "CI/CD Build Failure Prediction pipeline succeeded! Output generated in ./test/output/predictions.csv"
        }
        failure {
            echo "CI/CD pipeline failed. Check stage logs for details."
        }
    }
}
