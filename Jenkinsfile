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
        stage('Run Pytest'){
            steps{
                bat 'python -m pytest -v'
            }
        }
    }
}