pipeline {
    agent {
        label 'python'
    }

    options {
        skipDefaultCheckout(true)
        timestamps()
        disableConcurrentBuilds()
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/python -m pip install \
                        -r requirements.txt
                '''
            }
        }

        stage('Static Code Analysis') {
            steps {
                sh '''
                    .venv/bin/python -m pylint \
                        --rcfile=.pylintrc \
                        app.py test_app.py \
                        > pylint-report.txt 2>&1
                '''
            }
            post {
                always {
                    archiveArtifacts(
                        artifacts: 'pylint-report.txt',
                        allowEmptyArchive: true
                    )

                    sh 'cat pylint-report.txt || true'
                }
            }
        }

        stage('Unit Tests') {
            steps {
                sh '''
                    .venv/bin/python -m unittest -v
                '''
            }
        }

        stage('Main Branch Verification') {
            when {
                branch 'main'
            }
            steps {
                echo 'Main branch successfully verified'
            }
        }

        stage('Development Branch Verification') {
            when {
                branch 'develop'
            }
            steps {
                echo 'Development branch successfully verified'
            }
        }
    }

    post {
        success {
            echo 'Pipeline completed successfully'
        }

        failure {
            echo 'Pipeline failed. Check analysis results.'
        }

        always {
            echo "Branch: ${env.BRANCH_NAME}"
        }
    }
}