pipeline {
    agent any

    options {
        skipDefaultCheckout()
        disableConcurrentBuilds()
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r requirements.txt pytest
                '''
            }
        }

        stage('Test') {
            steps {
                sh '.venv/bin/python -m pytest -v'
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    APP_DIR="$HOME/hello-jenkins"
                    mkdir -p "$APP_DIR/data"

                    if [ -f "$APP_DIR/app.pid" ]; then
                        OLD_PID=$(cat "$APP_DIR/app.pid")

                        case "$(ps -p "$OLD_PID" -o args= || true)" in
                            *"flask --app app run --host=0.0.0.0 --port=5001"*)
                                kill "$OLD_PID" || true
                                sleep 1
                                ;;
                        esac
                    fi

                    nohup env -u GREETING \
                        JENKINS_NODE_COOKIE=dontKillMe \
                        FLASK_SKIP_DOTENV=1 \
                        DATA_DIR="$APP_DIR/data" \
                        .venv/bin/flask --app app run \
                        --host=0.0.0.0 --port=5001 \
                        > "$APP_DIR/app.log" 2>&1 < /dev/null &

                    echo $! > "$APP_DIR/app.pid"
                '''
            }
        }

        stage('Verify') {
            steps {
                sh '''
                    curl -f --retry 10 --retry-connrefused \
                        --retry-delay 1 http://localhost:5001

                    kill -0 "$(cat "$HOME/hello-jenkins/app.pid")"

                    echo "$BUILD_NUMBER" > version.txt
                '''

                archiveArtifacts artifacts: 'app.py,requirements.txt,test_app.py,Jenkinsfile,version.txt',
                                 fingerprint: true
            }
        }
    }
}
