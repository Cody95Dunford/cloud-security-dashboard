# Cloud Security Dashboard

A cloud-hosted cybersecurity findings management dashboard built with **Python, FastAPI, Docker, GitHub Actions, Terraform, and AWS**.

This project demonstrates application development, automated testing, containerization, continuous integration and delivery (CI/CD), Infrastructure as Code (IaC), and cloud security fundamentals.

## Project Overview

The Cloud Security Dashboard is a web application designed to provide a foundation for managing cybersecurity findings.

The project demonstrates how an application can be built, tested, containerized, and deployed to AWS using automated DevOps practices.

### Live Deployment

**Dashboard:** http://44.214.142.12

*Note: This deployment uses an automatically assigned EC2 public IP address, which may change.*

## Application Functionality

The application uses **FastAPI** to provide a backend API for managing cybersecurity findings. It is organized into several components that work together to process requests, validate information, and interact with the database.

### How the Application Works

1. **Request Handling:** A user or API client sends an HTTP request to the FastAPI application.
2. **Data Validation:** Pydantic schemas validate incoming information to ensure it follows the application's expected data structure.
3. **Application Logic:** The application processes the request using its models and API functionality.
4. **Database Interaction:** SQLAlchemy handles communication between the application and its SQLite database.
5. **Response:** FastAPI returns an appropriate HTTP response containing the requested information or the result of the operation.

### Core Application Components

| Component | File | Responsibility |
|---|---|---|
| Main application | `app/main.py` | Initializes FastAPI and defines application routes. |
| Database | `app/database.py` | Configures the database connection and SQLAlchemy sessions. |
| Models | `app/models.py` | Defines the database structure for application data. |
| Schemas | `app/schemas.py` | Defines and validates data structures used by the API. |

### Application Interfaces

The application provides several ways to interact with it:

- **Dashboard:** The main application interface.
- **Health Check:** The `/health` endpoint provides a way to check application availability.
- **API Documentation:** The `/docs` endpoint provides interactive API documentation through Swagger UI.

The application uses SQLite for data storage and SQLAlchemy for database operations. Its database location is configurable through the `DATABASE_URL` environment variable, allowing the application to use different database configurations.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application development |
| FastAPI | Web application and API framework |
| SQLAlchemy | Database interaction |
| SQLite | Application database |
| Pydantic | Data validation |
| Pytest | Automated testing |
| Docker | Application containerization |
| Docker Hub | Container image registry |
| GitHub Actions | CI/CD automation |
| Terraform | Infrastructure as Code |
| AWS EC2 | Application hosting |
| AWS VPC | Network isolation |
| AWS S3 | Remote Terraform state storage |
| AWS IAM | Instance permissions and access management |

## Architecture

The project uses a containerized application deployed to an AWS EC2 instance.

The deployment architecture includes:

- **Application:** FastAPI application running inside a Docker container.
- **Compute:** Amazon EC2 running Amazon Linux 2023.
- **Networking:** Custom VPC, public subnet, internet gateway, route table, and security group.
- **Container Registry:** Docker Hub stores the published application image.
- **Infrastructure Management:** Terraform provisions and manages AWS resources.
- **Remote State:** Amazon S3 stores Terraform state with versioning and server-side encryption.
- **Instance Management:** An existing AWS Academy instance profile provides Systems Manager permissions.

## CI/CD Pipelines

Two GitHub Actions workflows automate the development and deployment process.

### Build Pipeline

File: `.github/workflows/build.yml`

The build pipeline runs automatically when code is pushed to the `main` branch or a pull request targets `main`.

Pipeline steps:

1. Check out the repository.
2. Set up Python 3.12.
3. Install application and development dependencies.
4. Execute automated unit and integration tests.
5. Build the Docker image.
6. Authenticate with Docker Hub.
7. Publish the Docker image to Docker Hub.

The Docker image is published using both a `latest` tag and a commit-specific tag.

### Release Pipeline

File: `.github/workflows/release.yml`

The release pipeline can be manually triggered through GitHub Actions.

Pipeline steps:

1. Check out the repository.
2. Install Terraform.
3. Authenticate with AWS using GitHub repository secrets.
4. Initialize Terraform.
5. Generate an infrastructure execution plan.
6. Apply the Terraform configuration.

Terraform uses an Amazon S3 remote backend to maintain infrastructure state between local development and GitHub Actions.

## Automated Testing

The project includes unit and integration tests using Pytest.

**13 automated tests successfully passed.**

Tests are organized into:

- `tests/unit/` – Unit tests for application schemas and models.
- `tests/integration/` – Integration tests for API functionality and database interactions.

The build pipeline requires successful tests before publishing a new Docker image.

## Infrastructure as Code

Terraform manages the AWS infrastructure in the `iac/` directory.

Infrastructure components include:

- Amazon VPC
- Public subnet
- Internet gateway
- Route table and association
- Security group
- Amazon EC2 instance
- Existing AWS Academy instance profile

Additional infrastructure security configurations include:

- Encrypted EC2 root storage.
- IMDSv2 enforcement for EC2 instance metadata.
- Systems Manager permissions through the existing lab role.
- S3 server-side encryption.
- S3 bucket versioning.
- S3 public access blocking.

## Branch Protection and Development Workflow

To help maintain code quality and protect the stability of the application, the repository uses a separate development branch and a protected `main` branch strategy.

### Branch Structure

- **`main`** – The primary branch containing the stable, reviewed version of the project.
- **`testing-env`** – A development branch used to test changes and new features before they are merged into `main`.

### Branch Protection

The `main` branch is intended to be protected with the following security controls:

- **Pull requests required:** Changes must be submitted through a pull request instead of being pushed directly to `main`.
- **Automated status checks:** The automated test job must pass before a pull request can be merged.
- **Conversation resolution:** Review conversations must be resolved before merging.
- **Linear history:** Merge commits are restricted to maintain a clean and traceable commit history.
- **Force pushes and branch deletion:** These actions are restricted to help prevent accidental loss or rewriting of project history.

### Development Workflow

The development process follows these steps:

1. Create or make changes on the `testing-env` branch.
2. Commit and push changes to GitHub.
3. Open a pull request targeting `main`.
4. Allow the GitHub Actions build pipeline to run automated tests.
5. Verify that all required checks pass.
6. Merge the pull request into `main`.
7. The build pipeline publishes the updated Docker image.

This workflow helps prevent untested changes from reaching the primary branch and demonstrates the use of version control security, automated testing, and CI/CD practices.

## Security Considerations

Security was considered throughout the development and deployment process.

Implemented security measures include:

- AWS credentials stored in GitHub repository secrets rather than hardcoded in workflow files.
- Terraform state stored in a private, encrypted S3 bucket.
- EC2 root volume encryption.
- IMDSv2 required for instance metadata access.
- No direct SSH ingress rule in the EC2 security group.
- Systems Manager access through an IAM instance profile.

### Known Limitations

This project is a learning and portfolio environment, not a production-ready deployment.

- The dashboard currently uses HTTP rather than HTTPS.
- The application is publicly accessible through its EC2 public IP.
- AWS Academy credentials are temporary and require periodic updates.
- The EC2 public IP address is not guaranteed to remain permanent.
- Additional production security controls, monitoring, and centralized logging would be needed.

## Repository Structure

```text
cloud-security-dashboard/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── schemas.py
├── tests/
│   ├── unit/
│   └── integration/
├── .github/
│   └── workflows/
│       ├── build.yml
│       └── release.yml
├── iac/
│   ├── main.tf
│   ├── variables.tf
│   ├── outputs.tf
│   └── terraform.tfvars
├── Dockerfile
├── requirements.txt
├── requirements-dev.txt
├── README.md
└── .gitignore
```

## Running Locally

### Prerequisites

- Python 3.12
- Git
- Docker (optional for containerized execution)

### Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/cloud-security-dashboard.git
cd cloud-security-dashboard
```

Create and activate a virtual environment.

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements-dev.txt
```

Start the application:

```powershell
uvicorn app.main:app --reload
```

Access the application:

- Dashboard: http://127.0.0.1:8000/
- Health check: http://127.0.0.1:8000/health
- API documentation: http://127.0.0.1:8000/docs

### Running Tests

```bash
python -m pytest tests/ -v
```

### Running with Docker

Build the Docker image:

```bash
docker build -t cloud-security-dashboard:latest .
```

Run the container:

```bash
docker run --name cloud-security-dashboard -p 8000:8000 -v dashboard_data:/data cloud-security-dashboard:latest
```

## Infrastructure Deployment

Terraform configuration is located in the `iac/` directory.

Initialize Terraform:

```bash
terraform init
```

Validate the configuration:

```bash
terraform validate
```

Review planned infrastructure changes:

```bash
terraform plan
```

Deploy infrastructure:

```bash
terraform apply
```

**Important:** AWS credentials, Terraform variables, and remote state configuration must be properly configured before deployment. Never commit AWS credentials, Terraform state files, or sensitive variable files to GitHub.

## Project Goals and Learning Outcomes

This project provided hands-on experience with:

- Developing a Python-based web application.
- Writing unit and integration tests.
- Building and publishing Docker images.
- Creating automated GitHub Actions workflows.
- Provisioning AWS infrastructure with Terraform.
- Managing remote Terraform state using S3.
- Working with AWS IAM roles and instance profiles.
- Deploying and operating a containerized application in AWS.
- Applying cloud security best practices.

---

**Project:** Cloud Security Dashboard  
**Category:** Cloud Computing | Cybersecurity | DevOps | Infrastructure as Code