
pipeline {
    agent any

    environment {
        GEMINI_API_KEY = credentials('GEMINI_API_KEY')
        GOOGLE_API_KEY = credentials('GEMINI_API_KEY')
    }

    stages {
        stage('Environment Check') {
            steps {
                bat 'python --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Run Pytest') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'MYSQL_CREDENTIALS',
                    usernameVariable: 'MYSQL_USER',
                    passwordVariable: 'MYSQL_PASSWORD'
                )]) {
                    withEnv([
                        'MYSQL_HOST=localhost',
                        'MYSQL_PORT=3306',
                        'MYSQL_DATABASE=ai_test_case_generator'
                    ]) {
                        bat 'python -m pytest -v'
                    }
                }
            }
        }
    }
}
