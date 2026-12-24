# Coupon API - Karate

Proyecto de ejemplo con una API ficticia y tests generados con Claude.
Incluye automatizacion de API Testing, reportes HTML de Karate y Allure,
y una integracion preparada para Jenkins y Xray Cloud.

`<sub>`{=html}Sample project with a fictitious API and Claude-generated
tests. Includes API test automation, Karate and Allure HTML reports, and
integration prepared for Jenkins and Xray Cloud.`</sub>`{=html}

`<sub>`{=html}Projet d'exemple avec une API fictive et des tests generes
avec Claude. Inclut l'automatisation des tests API, les rapports HTML
Karate et Allure, ainsi qu'une integration preparee pour Jenkins et Xray
Cloud.`</sub>`{=html}

## Tecnologias

  Tecnologia      Version / Uso
  --------------- --------------------------------------------
  Java            11 o superior
  Maven           Gestion y ejecucion
  Karate          1.4.1
  JUnit           5
  Allure Karate   2.28.1
  Allure Maven    2.12.0
  Python          3
  Jenkins         CI/CD
  Xray Cloud      Gestion de resultados de testing
  Claude          Asistencia en diseno y generacion de tests

## Requisitos

-   Java 11 o superior.
-   Maven.
-   Python 3.
-   Navegador web para visualizar los reportes HTML.

## Ejecucion

La API mock debe estar disponible antes de ejecutar los tests.

**1. Iniciar la API**

Terminal 1:

``` bash
python3 mock/mock_api.py
```

**2. Ejecutar todos los tests**

Terminal 2:

``` bash
mvn clean test
```

**3. Ejecutar unicamente los tests Smoke**

``` bash
mvn clean test "-Dkarate.options=--tags @smoke"
```

## Reportes de ejecucion

El proyecto genera dos reportes HTML complementarios.

### 1. Karate HTML Report

Reporte nativo de Karate con informacion detallada de la ejecucion:

-   Features y escenarios.
-   Resultados Passed / Failed.
-   Requests y responses HTTP.
-   Errores y trazas de ejecucion.
-   Tiempos de ejecucion.

Ubicacion:

``` text
target/karate-reports/karate-summary.html
```

### 2. Allure HTML Report

Integracion con Allure Karate para generar un dashboard visual de los
resultados.

Informacion disponible:

-   Resultados por escenario.
-   Estados Passed / Failed.
-   Pasos de ejecucion.
-   Duracion de los tests.
-   Evidencias y detalles registrados por el adaptador.

**Generar el reporte:**

``` bash
mvn allure:report
```

**Visualizar el reporte directamente:**

``` bash
mvn allure:serve
```

Ubicaciones:

``` text
target/
|-- allure-results/
|   |-- *-result.json
|   `-- *-container.json
|
`-- site/
    `-- allure-maven-plugin/
        `-- index.html
```

### 3. JUnit XML

Maven Surefire genera los resultados XML para su integracion con
herramientas de CI/CD.

Ubicacion:

``` text
target/surefire-reports/
```

## Estructura de reportes

``` text
target/
|
|-- karate-reports/
|   `-- karate-summary.html
|
|-- allure-results/
|   |-- *-result.json
|   `-- *-container.json
|
|-- site/
|   `-- allure-maven-plugin/
|       `-- index.html
|
`-- surefire-reports/
    `-- TEST-*.xml
```

## Jenkins & Xray Cloud

El proyecto incluye un `Jenkinsfile` preparado para automatizar la
ejecucion de los tests y gestionar sus resultados.

Requisitos de configuracion:

-   Jenkins configurado con Java y Maven.
-   Agente con acceso a la API mock o a una API desplegada y accesible.
-   Credenciales de Xray Cloud configuradas en Jenkins.
-   Configuracion de importacion de resultados en Xray Cloud.

Los reportes Karate, Allure y JUnit pueden utilizarse como evidencias de
ejecucion dentro del pipeline.

El `Jenkinsfile` necesita Xray Cloud, sus credenciales y una API
accesible desde el agente.

## AI-assisted test design

Claude se utiliza como asistente para:

-   Diseno de escenarios de prueba.
-   Generacion de casos de prueba.
-   Identificacion de escenarios negativos.
-   Definicion de criterios de aceptacion.
-   Ampliacion de la cobertura funcional de la API.

------------------------------------------------------------------------

**QA Automation \| API Testing \| Karate \| Java \| Maven \| Allure \|
Jenkins \| Xray \| AI-assisted Testing**
