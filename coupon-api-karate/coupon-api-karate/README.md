# Coupon API - Karate

Sample project with a fictitious API and Claude-generated tests. It includes API test automation, Karate and Allure HTML reports, and an integration prepared for Jenkins and Xray Cloud.

## Tech Stack

| Technology    | Version / Purpose                          |
|---------------|--------------------------------------------|
| Java          | 11 or higher                               |
| Maven         | Build and test execution                   |
| Karate        | 1.4.1                                      |
| JUnit         | 5                                          |
| Allure Karate | 2.28.1                                     |
| Allure Maven  | 2.12.0                                     |
| Python        | 3 (mock API)                               |
| Docker        | Mock API container                         |
| Jenkins       | CI/CD                                      |
| Xray Cloud    | Test result management                     |
| Claude        | AI-assisted test design and generation     |

## Prerequisites

- Java 11 or higher
- Maven
- Python 3
- Docker
- A web browser to view the HTML reports

## Getting Started

The mock API must be running before you execute the tests.

### 1. Start the mock API

In a first terminal:

```bash
docker build -t mock-api .
docker run --rm -p 8080:8080 mock-api
```

### 2. Run all tests

In a second terminal:

```bash
mvn clean test
```

### 3. Run only the smoke tests

```bash
mvn clean test "-Dkarate.options=--tags @smoke"
```

## Test Reports

The project produces two complementary HTML reports, plus JUnit XML results for CI/CD tools.

### Karate HTML Report

Karate's native report, with detailed execution information:

- Features and scenarios
- Passed / failed results
- HTTP requests and responses
- Errors and stack traces
- Execution times

### Allure HTML Report

A visual dashboard built through the Allure Karate integration:

- Results per scenario
- Passed / failed status
- Execution steps
- Test duration
- Evidence and details recorded by the adapter

Generate the report:

```bash
mvn allure:report
```

Or generate it and open it directly in the browser:

```bash
mvn allure:serve
```

### JUnit XML

Maven Surefire generates XML results for integration with CI/CD tools.

### Output structure

```text
target/
|-- karate-reports/
|   `-- karate-summary.html
|-- allure-results/
|   |-- *-result.json
|   `-- *-container.json
|-- site/
|   `-- allure-maven-plugin/
|       `-- index.html          # created by mvn allure:report
`-- surefire-reports/
    `-- TEST-*.xml
```

## Jenkins and Xray Cloud

The project includes a `Jenkinsfile` to automate test execution and manage the results. The Karate, Allure and JUnit reports can be used as execution evidence within the pipeline.

Configuration requirements:

- Jenkins configured with Java and Maven
- An agent with access to the mock API, or to a deployed and reachable API
- Xray Cloud credentials configured in Jenkins
- Xray Cloud result import configured

## AI-Assisted Test Design

Claude is used as an assistant to:

- Design test scenarios
- Generate test cases
- Identify negative scenarios
- Define acceptance criteria
- Expand the functional coverage of the API

---

**QA Automation | API Testing | Karate | Java | Maven | Allure | Jenkins | Xray | AI-Assisted Testing**