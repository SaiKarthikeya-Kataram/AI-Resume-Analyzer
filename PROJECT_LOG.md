# AI-Powered Resume Analyzer - Project Learning Log

## Project Information

- Developer: Sai Karthikeya Kataram
- Education: B.Tech CSE (AI with Visual Intelligence)
- Career Goal: AI Engineer
- Project Start Date: 26 December 2026
- Target Duration: 10-12 days
- Learning Approach: 40% theory, 60% implementation
- GitHub Username: SaiKarthikeya-Kataram
- Repository: AI-Resume-Analyzer

## Project Objective

Build an AI-powered web application that analyzes resumes,
identifies skill gaps, generates personalized learning
roadmaps, recommends projects, and provides interview
questions based on the user's desired career role.

## Planned Technology Stack

- Python 3.13.17
- HTML
- CSS
- JavaScript (if required)
- Flask
- SQL
- SQLAlchemy
- TiDB
- PyMySQL
- OpenAI API
- pypdf
- python-docx
- JSON
- Git and GitHub

---

# Day 1 - Web Development Fundamentals

Date: 26 December 2026
Status: In Progress

## Topic 1 - How Websites Work

### Concepts Learned

- Website and web browser
- Client-server architecture
- Client requests
- Server responses

### Key Understanding

The client sends a request to the server.
The server processes the request and returns a response.

Quiz Score: 4/4

## Topic 2 - Frontend, Backend and Database

### Concepts Learned

- Frontend displays the user interface.
- Backend processes requests and application logic.
- Database stores and retrieves information.
- HTML creates website structure.
- CSS controls website appearance.
- JavaScript adds interactive behaviour.
- Flask connects Python to web requests.

Quiz Score: 6/6

## Topic 3 - HTTP, Requests and Responses

### Concepts Learned

- HTTP and HTTPS
- HTTP requests and responses
- GET, POST, PUT and DELETE methods
- HTTP status codes
- URLs and routes
- localhost and ports
- Application Programming Interfaces (APIs)

### Important Status Codes

- 200: OK
- 201: Created
- 302: Redirect
- 400: Bad Request
- 401: Unauthorized
- 403: Forbidden
- 404: Not Found
- 429: Too Many Requests
- 500: Internal Server Error

Quiz Score: 10/10

### Overall Quiz Performance

Total Score: 20/20 (100%)

## Topic 4 - Project Setup

### Completed Tasks

- [x] Created GitHub repository
- [x] Cloned repository into laptop
- [x] Opened project in VS Code
- [x] Verified Git remote connection
- [x] Verified main branch
- [x] Installed Python Install Manager
- [x] Installed Python 3.13.17
- [x] Created project virtual environment
- [x] Activated virtual environment
- [x] Verified Python executable and pip
- [x] Configured project-specific .gitignore
- [x] Verified Git exclusion rules
- [x] Confirm VS Code interpreter selection
- [x] Save PROJECT_LOG.md
- [ ] Make first project setup commit
- [ ] Push changes to GitHub

## Development Environment

- Operating System: Windows
- Editor: VS Code
- Project Python Version: 3.13.17
- pip Version: 26.2.2
- Virtual Environment: .venv
- Git Branch: main

## Important Commands Used

### Git Commands

    git status
    git remote -v
    git branch

### Python Installation

    py install 3.13
    py -3.13 --version
    py list

### Virtual Environment

    py -3.13 -m venv .venv
    .\.venv\Scripts\Activate.ps1

### Python Verification

    python --version
    python -c "import sys; print(sys.executable)"
    python -m pip --version

### Git Security Verification

    git check-ignore -v .venv/
    git check-ignore -v .env
    git check-ignore -v uploads/resume.pdf
    git check-ignore -v .env.example

## Errors Encountered and Solutions

### Error 1 - Python Not Recognized

Problem:
PowerShell could not find a working Python executable.
The python command pointed to a Microsoft Store alias.

Solution:
Installed Python Install Manager and Python 3.13.17.

Status: Resolved

### Error 2 - Python Launcher Not Available

Problem:
The py command was not recognized.

Solution:
Installed and configured Python Install Manager.

Status: Resolved

### Error 3 - Older Python Interpreter

Problem:
VS Code initially detected Anaconda Python 3.9.16.

Solution:
Installed Python 3.13.17 separately without removing Anaconda.

Status: Resolved

### Error 4 - PowerShell Execution Policy

Problem:
Activate.ps1 could not run because script execution
was disabled.

Solution:

    Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned

Activated the virtual environment again.

Status: Resolved for the current terminal session.

Note:
The process-scoped execution policy expires when
the terminal closes.

## Security Practices

- Never commit API keys or database credentials.
- Never store passwords in plain text.
- Never commit private resumes.
- Ignore the .venv directory.
- Ignore .env files.
- Allow safe .env.example configuration files.
- Obtain consent before sending resume data to AI services.
- Review staged files before committing.
- Use HTTPS for production deployment.

## Git Ignore Verification

- .venv/ - Ignored
- .env - Ignored
- uploads/resume.pdf - Ignored
- .env.example - Allowed

All four checks passed.

## Files Created or Modified

- README.md - Initial repository documentation
- LICENSE - Repository license
- .gitignore - Project-specific exclusions added
- .venv/ - Local virtual environment
- PROJECT_LOG.md - Learning and development record

## Interview Questions and Answers

### What is a virtual environment?

An isolated Python environment that allows each project
to maintain its own dependencies and library versions.

### What is pip?

Python's package installer used to install external
Python libraries.

### What is .gitignore?

A file containing rules that tell Git which untracked
files and directories should be ignored.

### Why should API keys not be committed?

Exposed API keys can be misused, leading to unauthorized
access, security issues and unexpected API costs.

### What is the difference between frontend and backend?

Frontend handles the user interface. Backend handles
application logic, requests and communication with
databases and external services.

### What is the difference between GET and POST?

GET retrieves information. POST submits information
to a server for processing.

## Pending Day 1 Tasks

- [ ] Complete project setup
- [ ] Learn HTML fundamentals
- [ ] Create first HTML page
- [ ] Learn CSS fundamentals
- [ ] Design initial homepage
- [ ] Complete Day 1 revision
- [ ] Update project learning log

## Next Day Plan

Day 2 - Flask fundamentals, routing, templates,
and connecting Python with the frontend.

## Additional Notes

No application features have been implemented yet.
No OpenAI API requests have been made.
No paid API costs have been incurred.
Reference tutorial verification is pending.

