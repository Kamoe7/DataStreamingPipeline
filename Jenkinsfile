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

        stage('Run Prometheus'){
            steps{
                sh '''
                    docker stop prometheus || true
                    docker rm prometheus || true
                    docker run -d --name prometheus \
                        -p 9090:9090 \
                        -v /var/jenkins_home/workspace/DataStreamingPipeline/prometheus.yml:/prometheus.yml \
                        prom/prometheus \
                        --config.file=/prometheus.yml

                    '''
            }
        }
    }

    post{
        always{
            echo "pipeline completed"
        }
    }
    
}