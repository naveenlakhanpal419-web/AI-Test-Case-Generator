pipeline {
    agent any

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