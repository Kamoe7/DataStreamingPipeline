pipeline{
    agent any
    stages{
        stage('checkout'){
            steps{
                git branch: 'main' , url:"https://github.com/Kamoe7/DataStreamingPipeline.git"
            }   
        }
        stage('Build and compose'){
            steps{
                sh 'docker-compose down'
                sh 'docker-compose build'
                sh 'docker-compose up -d'
            }
        }
    }

    post{
        always{
            echo "pipeline completed"
        }
    }
    
}