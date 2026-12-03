# CEN4802 - Purchase Calculator

Author: Kaveen Amin

## Description

The Purchase Calculator is a Java web application that allows a user to enter
an item price and quantity and calculates the purchase subtotal, sales tax,
and final total.

## Technologies Used

- Java
- Jakarta Servlet
- Maven
- Apache Tomcat

## Build Process

This project uses Maven to automate the build and packaging process.

To build the application from the command line, run:

mvn clean package

Maven compiles the project and packages the application as a WAR file.

The generated artifact is located at:

target/cen4802-1.0-SNAPSHOT.war

## Running the Application

The generated WAR file can be deployed to the Apache Tomcat `webapps`
directory.

Tomcat can then be started from the command line using:

catalina.bat run

After Tomcat starts, the application can be accessed in a web browser at:

http://localhost:8080/cen4802/

## Automated Build Modification

For Assignment 2, the application was modified and rebuilt using Maven.
The newly generated WAR artifact was redeployed to Apache Tomcat to verify
that the updated application reflected the source-code changes.

## Unit Testing

This project uses JUnit 5 for automated unit testing.

The unit tests are located in:

src/test/java/org/example/cen4802/PurchaseCalculatorTest.java

The tests verify:

- Purchase subtotal calculations
- 6.5% sales tax calculations
- Final total calculations
- Decimal-price input scenarios

To execute the unit tests separately, run:

mvn test

To run the complete automated build, including the unit tests, run:

mvn clean package

During the Maven build, the JUnit tests are executed automatically before the
application is packaged as a WAR file.

For Assignment 3, a deliberate change was made to the sales tax rate to verify
that the tests could detect incorrect application behavior. After the test
failure was identified, the correct 6.5% tax rate was restored and the complete
test suite passed successfully.

## Continuous Integration

This project uses GitHub Actions for continuous integration. The workflow is stored in `.github/workflows/ci.yml` and runs automatically when changes are pushed to the `main` branch.

The CI workflow checks out the repository, sets up Java 21, and runs:

mvn -B clean package

This command compiles the application, runs the JUnit tests, and packages the project as a WAR file. After a successful build, the WAR file is uploaded as a GitHub Actions artifact.

## Application Containerization

This project uses Docker to run the Java web application inside a container.

The application is first built and packaged using Maven:

mvn clean package

This command compiles the project, runs the JUnit tests, and produces the WAR file used by the Docker image.

The Docker image is built with:

docker build -t cen4802-app .

The container is started with:

docker run -d --name cen4802-container -p 8081:8080 cen4802-app

The application can then be accessed at:

http://localhost:8081/cen4802/

## Midterm Project - Integrated CI and Containerization Workflow

For the Midterm Project, the Purchase Calculator was updated with a new
discount calculation feature.

The user can enter an item price, quantity, and discount percentage. The
application calculates:

- Purchase subtotal
- Discount amount
- Sales tax on the discounted subtotal
- Final total

Additional JUnit tests were added to verify the discount calculation and the
final total after the discount is applied.

The project uses the existing Maven build process to compile the application,
run the automated unit tests, and package the application as a WAR file.

GitHub Actions is used for Continuous Integration. The CI workflow automatically
builds, tests, and packages the application from the version-controlled source.

The Midterm Project also integrates Docker with the CI workflow so that a
container image is created only after the Maven build and unit tests complete
successfully.

The complete workflow is:

Source Code -> Maven Build -> Unit Tests -> WAR Package -> Docker Image ->
Running Container

## Assignment 6 - Kubernetes Application Deployment

For Assignment 6, the Purchase Calculator was deployed to a local Kubernetes
cluster provided by Docker Desktop.

The deployment uses the Docker image created through the previous CI workflow:

`cen4802-app:ec933e7e1d8743a662fbac275086dc173fc5c409`

The Kubernetes configuration is stored in:

- `k8s-deployment.yaml`
- `k8s-service.yaml`

The deployment starts with one application replica using container port 8080.

To deploy the application:


- kubectl apply -f k8s-deployment.yaml
- kubectl apply -f k8s-service.yaml

## Assignment 7 - Application Logging

For Assignment 7, logging was added to the Purchase Calculator using Java's
built-in `java.util.logging` framework.

The logging configuration is stored in:

`src/main/resources/logging.properties`

Logs are written to the console so they can be viewed through Docker using
`docker logs`.

The application uses multiple logging levels:

- `FINE` for detailed request information
- `INFO` for normal purchase calculations
- `WARNING` for unusually high discounts
- `SEVERE` for invalid input or errors

The application records information such as the item price, quantity, discount,
subtotal, sales tax, and final total.

A controlled invalid request was used to generate a `SEVERE` log entry and
demonstrate how errors can be investigated from the logs.

More than 100 application log entries were generated through normal application
requests. The logs were filtered using PowerShell and Docker commands to isolate
`WARNING` and `SEVERE` entries.

The minimum logging level was also changed from `INFO` to `FINE` to demonstrate
how the logging configuration controls the amount of information recorded.

## Assignment 8 - Systems Monitoring

For Assignment 8, systems monitoring was added to the Purchase Calculator using
Docker monitoring tools.

The application was monitored while running inside the:

`cen4802-logging-container`

Docker commands such as `docker stats` and `docker top` were used to monitor
the application's resource usage and running processes.

The monitoring information included:

- CPU usage
- Memory usage
- Memory percentage
- Network I/O
- Block I/O
- Number of running processes

Under normal or mostly idle conditions, the application had a baseline CPU usage
of approximately `0.20%` and memory usage of `125.1 MiB`.

Additional workload was generated by using multiple PowerShell background jobs
to send HTTP requests to the Purchase Calculator.

During the workload, CPU usage increased to approximately `73.10%` and memory
usage increased to `151.2 MiB`.

The baseline and workload measurements were compared to observe how the
application's resource usage changed while processing additional activity.

After the workload completed, `docker stats` was used again and CPU usage
returned to approximately `0.11%`.

The `docker top` command was also used to inspect the container and verify that
the Java/Tomcat process was still running correctly.

## Assignment 9 - Software Profiling

For Assignment 9, software profiling was added to the Purchase Calculator using
Java Flight Recorder (JFR).

The application was profiled while running inside the:

`cen4802-logging-container`

Java Flight Recorder was started using `jcmd` and profiling information was
collected while the application was processing multiple HTTP requests.

The profiling information included:

- Object allocation activity
- Thread activity
- CPU-related events
- Heap and memory activity
- JVM execution information

## Assignment 10 - Infrastructure as Code

For Assignment 10, Infrastructure as Code was added to the Purchase Calculator
using Terraform.

The Terraform configuration is stored in:

`terraform/main.tf`

Terraform was configured with the Docker provider and used the existing:

`cen4802-logging:latest`

Docker image.

The infrastructure managed by Terraform included:

- A Docker network
- A Purchase Calculator container
- Port mapping
- Container memory settings
- Container restart configuration

The Terraform configuration was validated and an execution plan was reviewed
before the infrastructure was created.

Terraform successfully created the Docker network and container, and the
Purchase Calculator was verified to be working through port `8084`.

A configuration change was then made by increasing the container memory from
`256 MB` to `384 MB`.

Terraform detected the change and updated the existing container without
creating a new network or unrelated resources.

The updated memory limit was verified using Docker after the change was
applied.

Finally, Terraform was used to destroy the infrastructure created for the
assignment. Docker commands were then used to verify that the managed container
and network were successfully removed.

A workload was generated using multiple PowerShell background jobs that sent
HTTP POST requests to the Purchase Calculator while JFR was recording.

The profiling results showed that a large allocation hotspot was associated with
`java.util.HashMap.newNode`. Further investigation showed that this allocation
was related to JVM/JFR activity rather than directly to the Purchase Calculator
calculation logic.

A second profiling session was used to collect cleaner allocation information.
The results showed allocation activity related to console logging, including
`StreamEncoder.write` and `SimpleFormatter.format`.

Based on these results, one potential performance improvement would be to use
the `INFO` logging level instead of `FINE` during normal application operation
to reduce detailed logging and formatting overhead.


## CEN4802 Final Project - Integrated DevOps Workflow

For the Final Project, the existing Purchase Calculator was extended with
automated load testing integrated into the GitHub Actions CI workflow.

The load testing script is stored in:

`scripts/load_test.py`

The script was developed using Python and sends multiple HTTP POST requests
to the Purchase Calculator running inside a Docker container.

The automated load test collects:

- Total HTTP requests
- Successful requests
- Failed requests
- Average response time
- 95th-percentile response time
- Total test duration

The script was first tested locally using 100 requests with 10 concurrent
workers. All 100 requests completed successfully with no failures.

A controlled test using an invalid endpoint was also performed to verify
that the script correctly detects unsuccessful requests.

The GitHub Actions workflow was updated to:

- Run automatically for pull requests targeting `main`
- Build and test the Java application using Maven and JUnit
- Package the application as a WAR file
- Build the Docker image
- Start the containerized application
- Run the Python load testing script
- Upload the load testing results as a GitHub Actions artifact

The load testing results are saved in:

`load-test-report.json`

The GitHub Actions workflow successfully completed the automated load test
with 100 successful requests and no failures.

The workflow also generated the WAR artifact, Docker image artifact, and
load testing report.

This enhancement connects automated testing, continuous integration, and
application containerization into the existing DevOps workflow.