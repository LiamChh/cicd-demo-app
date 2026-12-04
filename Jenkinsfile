pipeline {
    agent any

    options {
        skipDefaultCheckout()
        disableConcurrentBuilds()
    }

    parameters {
        string(name: 'REPO_URL', defaultValue: 'https://github.com/LiamChh/cicd-demo-app.git')
        string(name: 'GIT_BRANCH', defaultValue: 'master')
        booleanParam(name: 'RUN_TESTS', defaultValue: true)
        booleanParam(name: 'DEPLOY', defaultValue: false)
        string(name: 'APP_PORT', defaultValue: '18080')
    }

    stages {
        stage('Checkout') {
            steps {
                deleteDir()
                script {
                    if (!params.REPO_URL.trim() || !params.GIT_BRANCH.trim()) {
                        error('REPO_URL and GIT_BRANCH must not be empty')
                    }

                    git url: params.REPO_URL.trim(),
                        branch: params.GIT_BRANCH.trim()

                    env.COMMIT_SHA = sh(
                        script: 'git rev-parse HEAD',
                        returnStdout: true
                    ).trim()

                    env.IMAGE_NAME = "student-app:${env.BUILD_NUMBER}-${env.COMMIT_SHA.take(7)}"

                    echo "Commit SHA: ${env.COMMIT_SHA}"
                    echo "Branch: ${params.GIT_BRANCH}"
                    echo "BUILD_NUMBER: ${env.BUILD_NUMBER}"
                }
            }
        }

        stage('Validate') {
            steps {
                script {
                    if (!params.REPO_URL.trim() || !params.GIT_BRANCH.trim()) {
                        error('Repository and branch are required')
                    }

                    def port = params.APP_PORT.trim()

                    if (!(port ==~ /[0-9]{4,5}/) ||
                        port.toInteger() < 1024 ||
                        port.toInteger() > 65535) {
                        error('APP_PORT must be between 1024 and 65535')
                    }

                    env.PORT = port.toInteger().toString()

                    if (params.DEPLOY && !params.RUN_TESTS) {
                        error('Deployment without tests is forbidden')
                    }

                    for (def file in [
                        'README.md',
                        'requirements.txt',
                        'Jenkinsfile',
                        'Dockerfile',
                        '.dockerignore',
                        'ansible.cfg',
                        'ansible/deploy.yml',
                        'src/calculator.py',
                        'src/http_server.py',
                        'tests/test_calculator.py',
                        'tests/test_http_server.py'
                    ]) {
                        if (!fileExists(file)) {
                            error("Missing file: ${file}")
                        }
                    }
                }
            }
        }

        stage('Lint') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r requirements.txt
                    .venv/bin/flake8 src tests
                '''
            }
        }

        stage('Test') {
            when {
                expression { params.RUN_TESTS }
            }
            steps {
                script {
                    def result = sh(
                        script: '.venv/bin/coverage run -m unittest discover -s tests -v',
                        returnStatus: true
                    )

                    sh '.venv/bin/coverage xml -o coverage.xml'

                    if (result != 0) {
                        error('Unit tests failed')
                    }
                }
            }
        }

        stage('Build Image') {
            steps {
                sh '''
                    docker build -t "$IMAGE_NAME" .

                    echo "Commit SHA: $COMMIT_SHA" > build-info.txt
                    echo "Branch: $GIT_BRANCH" >> build-info.txt
                    echo "BUILD_NUMBER: $BUILD_NUMBER" >> build-info.txt
                    echo "Image: $IMAGE_NAME" >> build-info.txt

                    cat build-info.txt
                '''
            }
        }

        stage('Deploy') {
            when {
                expression { params.DEPLOY }
            }
            steps {
                sh '''
                    export ANSIBLE_CONFIG="$PWD/ansible.cfg"
                    mkdir -p .venv/collections

                    .venv/bin/ansible-galaxy collection install community.docker:5.4.1

                    .venv/bin/ansible-playbook -i localhost, \
                        --syntax-check ansible/deploy.yml

                    .venv/bin/ansible-playbook -i localhost, \
                        ansible/deploy.yml \
                        -e "image_name=$IMAGE_NAME app_port=$PORT"
                '''
            }
        }

        stage('Verify') {
            when {
                expression { params.DEPLOY }
            }
            steps {
                sh '''
                    curl --fail --silent --show-error --max-time 10 \
                        "http://127.0.0.1:$PORT/health" -o health.json

                    cat health.json

                    .venv/bin/python -c 'import json; assert json.load(open("health.json")) == {"status": "ok"}'
                '''
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'build-info.txt,coverage.xml',
                             allowEmptyArchive: true

            echo "Pipeline status: ${currentBuild.currentResult}"
        }

        success {
            echo 'Build completed successfully'
        }

        failure {
            echo 'Build failed'
        }
    }
}
