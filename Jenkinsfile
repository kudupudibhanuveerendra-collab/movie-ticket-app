pipeline {
    agent any
    stages {
        stage('Build') {
            steps {
                sh 'docker build -t movieappimg .'
            }
        }
        stage('Deploy') {
            steps {
                sh 'docker stop moviecont || true'
                sh 'docker rm moviecont || true'
                sh 'docker run -d -p 8086:5000 --restart unless-stopped --name moviecont movieappimg'
            }
        }
    }
}
