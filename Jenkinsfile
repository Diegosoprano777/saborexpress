pipeline {
    agent any

    environment {
        NOMBRE_PROYECTO = "GAES 5 - SaborExpress_ADSO"
        USE_SQLITE_CI   = "1"
        APP_BASE_URL    = "http://127.0.0.1:8000"
    }

    stages {
        stage('Checkout') {
            steps {
                echo "========== 1. CHECKOUT Y AUDITORÍA DE CÓDIGO (${NOMBRE_PROYECTO}) =========="
                checkout scm
                sh '''
                    ls -la
                    test -f "manage.py"
                    test -f "Dockerfile"
                    test -f "docker-compose.yml"
                    test -d "selenium-tests"
                    test -f "selenium-tests/pom.xml"
                    echo "Repositorio SaborExpress_ADSO y suite Selenium verificados correctamente."
                '''
            }
        }

        stage('Backend Unit Tests') {
            steps {
                echo "========== 2. PRUEBAS UNITARIAS DEL BACKEND (DJANGO) =========="
                sh '''
                    python3 -m venv venv_ci
                    . venv_ci/bin/activate
                    pip install --quiet -r requirements.txt
                    python manage.py test -v 2
                '''
            }
        }

        stage('Selenium E2E Tests') {
            steps {
                echo "========== 3. EJECUCIÓN DESATENDIDA DE SELENIUM (HEADLESS MODE) =========="
                sh '''
                    . venv_ci/bin/activate
                    rm -f db_ci.sqlite3
                    python manage.py migrate --noinput
                    python manage.py shell -c "from django.contrib.auth import get_user_model; U = get_user_model(); U.objects.filter(username='admin_ci').exists() or U.objects.create_superuser('admin_ci', 'ci@saborexpress.local', 'SaborCI2026*')"

                    # Levantar servidor Django en segundo plano para la prueba E2E real
                    python manage.py runserver 127.0.0.1:8000 --noreload < /dev/null > django_ci.log 2>&1 &
                    DJANGO_PID=$!
                    trap 'kill $DJANGO_PID 2>/dev/null || true' EXIT

                    # Esperar a que SaborExpress_ADSO esté listo
                    for i in $(seq 1 20); do
                        if curl -sf http://127.0.0.1:8000/admin/login/ > /dev/null; then
                            echo "Servidor SaborExpress_ADSO listo en http://127.0.0.1:8000"
                            break
                        fi
                        sleep 1
                    done

                    cd selenium-tests
                    mvn clean test
                '''
            }
        }
    }

    post {
        success {
            echo "[QUALITY GATE SUPERADO]: Las pruebas de backend y Selenium E2E pasaron en VERDE."
        }
        failure {
            echo "[QUALITY GATE FALLIDO]: Se detectó un error. Integración abortada."
        }
        always {
            echo "Guardando registros y reportes de JUnit/Maven (Post Actions)..."
            sh """
                mkdir -p reportes_ci
                echo "Build #${BUILD_NUMBER} | Proyecto: ${NOMBRE_PROYECTO} | Rama: ${env.GIT_BRANCH ?: 'main'}" > reportes_ci/resumen_ejecucion.txt
            """
            archiveArtifacts artifacts: 'reportes_ci/**, selenium-tests/target/surefire-reports/**', allowEmptyArchive: true
        }
    }
}