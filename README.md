# DevOps Employee Portal – AWS CI/CD Project

## 1. Project Overview

This project focuses on designing and implementing an end-to-end DevOps workflow by deploying a containerized Employee Portal application on Amazon Web Services (AWS).

The primary objective is to understand and implement key DevOps concepts such as Continuous Integration (CI), Continuous Delivery/Deployment (CD), containerization, load balancing, auto scaling, high availability, monitoring, and database replication.

The project will use **Jenkins, Docker, GitHub, and AWS** to automate the application build, testing, and deployment processes.

The infrastructure will initially be created and configured manually to understand the underlying AWS services and architecture. Infrastructure as Code (Terraform) may be introduced in a later phase.

## 2. Project Objectives

The project aims to achieve the following:

- Develop and containerize a web application.
- Maintain application source code using GitHub.
- Implement Continuous Integration using Jenkins.
- Automate Docker image creation.
- Store Docker images in Amazon Elastic Container Registry (ECR).
- Implement Continuous Delivery/Deployment using Jenkins.
- Deploy the application on Amazon EC2.
- Configure an Application Load Balancer (ALB).
- Implement Auto Scaling using EC2 Auto Scaling Groups.
- Configure Amazon RDS for persistent application data.
- Understand database replication and Multi-AZ deployments.
- Implement application monitoring using Amazon CloudWatch.
- Test application availability and recovery from infrastructure failures.

## 3. Application Description

The project uses a simple Flask-based Employee Portal.

The application provides the following functionality:

- Display employee records.
- Add new employees.
- Check application health.
- Display application instance information.

### Application endpoints

| Endpoint | Description |
|---|---|
| `/` | Employee Portal web interface |
| `/health` | Application health check |
| `/employees` | Retrieve employee records |
| `/employees` (POST) | Add a new employee |
| `/instance` | Display application instance information |

The initial version uses in-memory employee data. This will subsequently be migrated to Amazon RDS to support persistent storage and multiple application instances.

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python / Flask | Backend application |
| HTML, CSS, JavaScript | Frontend |
| Git | Version control |
| GitHub | Source code repository |
| Docker | Application containerization |
| Docker Compose | Local container management |
| Jenkins | CI/CD automation |
| Amazon EC2 | Compute infrastructure |
| Amazon ECR | Docker image registry |
| Amazon VPC | Network isolation |
| Application Load Balancer | Traffic distribution |
| EC2 Auto Scaling | Application scalability |
| Amazon RDS | Relational database |
| Amazon CloudWatch | Monitoring and alerting |

## 5. Proposed AWS Architecture

The application will eventually follow a highly available, multi-tier architecture.

### Architecture components

**Jenkins Server**
- Hosted on a dedicated EC2 instance.
- Responsible for CI/CD pipeline execution.
- Connects to GitHub and Amazon ECR.
- Automates application deployment.

**Application Layer**
- Application containers hosted on EC2 instances.
- Instances distributed across multiple Availability Zones.
- Application traffic distributed through an Application Load Balancer.
- EC2 Auto Scaling Group maintains the required application capacity.

**Database Layer**
- Amazon RDS hosts employee records.
- Database deployed in private subnets.
- Multi-AZ configuration introduced to improve database availability.

**Networking and Security**
- Custom Amazon VPC.
- Public and private subnets across multiple Availability Zones.
- Security Groups controlling communication between components.
- IAM roles and policies for secure AWS service access.

**Monitoring**
- Amazon CloudWatch for infrastructure and application monitoring.
- Metrics and alarms for CPU utilization, instance health, and application availability.

## 6. CI/CD Workflow

The project will implement an automated CI/CD pipeline using Jenkins.

### Continuous Integration (CI)

Whenever application code is pushed to GitHub:

1. Jenkins retrieves the latest source code.
2. Dependencies are installed.
3. Automated tests are executed.
4. The Docker image is built.
5. The image is tagged with a version identifier.
6. The image is pushed to Amazon ECR.

### Continuous Delivery / Deployment (CD)

Following successful CI execution:

1. Jenkins retrieves the approved Docker image from Amazon ECR.
2. The deployment process updates the application infrastructure.
3. New application instances are started using the updated image.
4. Application health checks are performed.
5. The deployment is validated through the Application Load Balancer.
6. Failed deployments are investigated and a rollback strategy is used where necessary.

Initially, deployment will include a manual approval step. Automated deployment will be introduced once the pipeline is stable.

## 7. Implementation Roadmap

The project will be implemented in phases.

| Phase | Description | Status |
|---|---|---|
| 1 | Develop Flask Employee Portal | Completed |
| 2 | Create GitHub repository and configure version control | Completed |
| 3 | Dockerize the application | Completed |
| 4 | Configure Docker Compose | Completed |
| 5 | Set up Jenkins on a dedicated EC2 instance | Planned |
| 6 | Implement Jenkins CI pipeline | Planned |
| 7 | Configure AWS VPC and networking | Planned |
| 8 | Configure Amazon ECR integration | Planned |
| 9 | Deploy application on EC2 using Jenkins CD | Planned |
| 10 | Configure Application Load Balancer | Planned |
| 11 | Configure EC2 Auto Scaling Group | Planned |
| 12 | Integrate Amazon RDS | Planned |
| 13 | Implement Multi-AZ database availability | Planned |
| 14 | Implement automated production-style deployment and rollback | Planned |
| 15 | Configure CloudWatch monitoring and alerts | Planned |
| 16 | Perform scalability and failure-recovery testing | Planned |

## 8. Scalability and High Availability Goals

A major objective of this project is to understand how applications behave when deployed across multiple servers.

The following scenarios will be implemented and tested:

- Run multiple application instances.
- Distribute incoming traffic using an Application Load Balancer.
- Scale EC2 instances based on CPU utilization.
- Maintain application availability across multiple Availability Zones.
- Replace unhealthy application instances automatically.
- Understand database Multi-AZ deployments and read replicas.
- Test application availability during instance failures.
- Validate application behavior during deployments.

The application will be made stateless by moving employee data from in-memory storage to a shared database before enabling multiple application instances.

## 9. Security Considerations

The project will follow basic AWS security best practices:

- Use IAM roles instead of hardcoded AWS credentials.
- Restrict inbound traffic using Security Groups.
- Keep application and database resources in private subnets where appropriate.
- Restrict database access to authorized application instances.
- Avoid committing passwords, access keys, tokens, and environment-specific secrets to GitHub.
- Use appropriate Jenkins credentials management.
- Configure least-privilege IAM permissions.

## 10. Cost Management

AWS resources will be created with cost awareness.

The following practices will be followed:

- Use appropriately sized EC2 instances.
- Configure AWS Budget alerts.
- Monitor NAT Gateway, EBS, RDS, and load balancer costs.
- Stop or delete resources when they are not required for testing.
- Avoid leaving unused infrastructure running.

## 11. Future Enhancements

After completing the AWS-based DevOps implementation, the project can be extended with:

- Terraform for Infrastructure as Code.
- Kubernetes for container orchestration.
- Amazon EKS for managed Kubernetes.
- Advanced deployment strategies such as blue-green and canary deployments.
- Centralized logging and advanced observability.
- Security scanning and image vulnerability assessment.

These enhancements are outside the initial implementation scope.

## 12. Current Project Scope

The initial implementation focuses on:

- GitHub
- Jenkins
- Docker
- Amazon EC2
- Amazon ECR
- Application Load Balancer
- EC2 Auto Scaling
- Amazon RDS
- Amazon CloudWatch

**Route 53 and Kubernetes are intentionally excluded from the initial project scope.**

## 13. Expected Learning Outcomes

By completing this project, the objective is to gain practical experience in:

- Building an end-to-end CI/CD pipeline.
- Automating application builds and deployments.
- Containerizing applications using Docker.
- Deploying workloads on AWS.
- Designing scalable and highly available infrastructure.
- Understanding load balancing and auto scaling.
- Implementing database persistence and replication.
- Monitoring infrastructure and application health.
- Troubleshooting deployment and infrastructure failures.

---

**Project:** DevOps Employee Portal  
**Repository:** https://github.com/wingsofrex/devops-employee-portal  
**Cloud Platform:** Amazon Web Services (AWS)  
**CI/CD Tool:** Jenkins  
**Containerization:** Docker  
**Application Framework:** Python Flask

*This is a learning-oriented, hands-on DevOps project designed to progressively evolve from a locally containerized application into a scalable and highly available AWS deployment.*