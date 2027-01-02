# AI-Powered Resume Analyzer - Project Learning Log

## Project Information

- Developer: Sai Karthikeya Kataram
- Education: B.Tech CSE (AI with Visual Intelligence)
- Career Goal: AI Engineer
- Career Target: Secure an internship within 3 months
- Project Start Date: 26 December 2026
- Target Duration: 10-12 days
- Learning Approach: 40% theory, 60% implementation
- GitHub Username: SaiKarthikeya-Kataram
- Repository: AI-Resume-Analyzer
- Repository URL: https://github.com/SaiKarthikeya-Kataram/AI-Resume-Analyzer
- Application Name: ResumeAI

## Project Objective

Build an AI-powered web application that analyzes resumes, identifies skill gaps, generates personalized learning roadmaps, recommends projects, and provides interview questions based on the user's desired career role.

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

## Initial Knowledge Before Starting the Project

### Existing Knowledge

- Python fundamentals
- Functions
- Dictionaries
- Loops and conditional statements
- Basic file handling
- Git and GitHub fundamentals
- Branches, pull requests and merge conflicts

### Previously Completed Projects

- Python Calculator
- Student Result Management System
- Password Manager

### Technologies New to the Developer

- HTML
- CSS
- JavaScript
- Flask
- SQL
- SQLAlchemy
- TiDB
- Web development
- User authentication
- LLM API integration

---
# Day 1 - Web Development Fundamentals

Date: 26 December 2026

Status: Completed

## Day 1 Objectives

- [x] Understand how websites work
- [x] Understand frontend, backend and database
- [x] Learn HTTP and APIs
- [x] Configure project development environment
- [x] Learn HTML fundamentals
- [x] Implement HTML practical exercises
- [x] Learn CSS fundamentals
- [x] Build a professional responsive dashboard
- [x] Complete revision and final assessment

## Topic 1 - How Websites Work

### Concepts Learned

- Website and web browser
- Client-server architecture
- Client requests
- Server responses

### Key Understanding

The client sends a request to the server. The server processes the request and returns a response.

Quiz Score: 4/4 (100%)

## Topic 2 - Frontend, Backend and Database

### Concepts Learned

- Frontend displays the user interface.
- Backend processes requests and application logic.
- Database stores and retrieves information.
- HTML creates website structure.
- CSS controls website appearance.
- JavaScript adds interactive behaviour.
- Flask connects Python to web requests.

Quiz Score: 6/6 (100%)

## Topic 3 - HTTP, Requests and Responses

### Concepts Learned

- HTTP and HTTPS
- HTTP requests and responses
- GET, POST, PUT and DELETE methods
- HTTP status codes
- URLs and routes
- localhost and ports
- Application Programming Interfaces (APIs)

### Important HTTP Methods

- GET: Retrieve information
- POST: Submit information for processing
- PUT: Replace or update a resource
- DELETE: Delete a resource

### Important Status Codes

- 200: OK
- 201: Created
- 302: Found / Redirect
- 400: Bad Request
- 401: Unauthorized
- 403: Forbidden
- 404: Not Found
- 429: Too Many Requests
- 500: Internal Server Error

Quiz Score: 10/10 (100%)

### Overall Web Fundamentals Quiz Performance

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
- [x] Selected VS Code interpreter, as recorded by developer
- [x] Saved PROJECT_LOG.md
- [x] Made first project setup commit
- [x] Pushed initial setup changes to GitHub

### Development Environment

- Operating System: Windows
- Editor: VS Code
- Project Python Version: 3.13.17
- pip Version: 26.2.2
- Virtual Environment: .venv
- Git Branch: main

### Hardware

- Laptop: Dell G15 5511
- Processor: Intel Core i7-11800H
- RAM: 16 GB
- GPU: NVIDIA GeForce RTX 3050 Laptop GPU
- VRAM: 4 GB

### Important Commands Used

#### Git Commands

    git status
    git remote -v
    git branch

#### Python Installation

    py install 3.13
    py -3.13 --version
    py list

#### Virtual Environment

    py -3.13 -m venv .venv
    .\.venv\Scripts\Activate.ps1

#### Python Verification

    python --version
    python -c "import sys; print(sys.executable)"
    python -m pip --version

#### Git Security Verification

    git check-ignore -v .venv/
    git check-ignore -v .env
    git check-ignore -v uploads/resume.pdf
    git check-ignore -v .env.example

#### Initial GitHub Commit

    git add .gitignore PROJECT_LOG.md
    git diff --cached --stat
    git commit -m "Initialize project environment and learning documentation"
    git push origin main
    git status

Initial setup commit and push were completed according to developer confirmation.

## Topic 5 - HTML Fundamentals

### Concepts Learned

- HTML stands for HyperText Markup Language.
- HTML defines the structure of a webpage.
- Opening and closing tags
- Void elements
- HTML attributes
- Parent and child elements
- HTML document structure
- DOCTYPE declaration
- Head and body sections
- Page title
- UTF-8 character encoding
- Viewport configuration
- Semantic HTML

### Important HTML Elements

- h1, h2, h3 - Headings
- p - Paragraph
- div - Generic container
- span - Inline container
- a - Hyperlink
- img - Image
- button - Button
- input - Input field
- form - Form container
- label - Input label
- textarea - Multiline text input
- select - Dropdown menu
- option - Dropdown option
- header - Header section
- main - Primary content
- aside - Sidebar or complementary content
- nav - Navigation
- section - Content section
- link - External resource connection

### Practical Implementation

- Created index.html.
- Generated HTML boilerplate using VS Code Emmet.
- Added page title.
- Added headings and paragraphs.
- Created the first webpage.
- Opened and tested the webpage in a browser.

### Important VS Code Shortcut

Typing ! and accepting the Emmet suggestion generates a basic HTML document structure.

Quiz Score: 5/5 (100%)

## Topic 6 - HTML Practical Implementation

### Concepts Learned

- HTML forms
- Input fields
- Form labels
- File selection
- Dropdown menus
- Textareas
- Checkboxes
- Buttons
- Basic form validation attributes

### Input Types Learned

- text
- email
- password
- number
- file
- checkbox
- submit

### Important Attributes

- type: Defines input behaviour.
- id: Identifies an element.
- name: Defines the field name used during form submission.
- placeholder: Displays temporary hint text.
- required: Requires a value during applicable form validation.
- for: Connects a label to an input ID.
- accept: Provides file type selection hints.
- class: Groups elements for styling.
- href: Defines a link destination.

### Important Understanding

An input with name="role" and a user-entered value of "AI Engineer" can be represented in submitted form data as:

    {"role": "AI Engineer"}

The name attribute identifies the submitted field. The placeholder attribute only provides hint text.

### Practical Implementation

- Created a target job role input.
- Created a PDF and DOCX file picker.
- Created a resume text area.
- Created a consent checkbox.
- Created an Analyze Resume button.
- Tested form controls in the browser.
- Practiced dropdown menus before choosing a free-text target role field.

### Assessment

- Initial HTML assessment: 7/10 (70%)
- Targeted retest: 2/3
- Final follow-up question: Correct after explanation

### Learning Difficulties

Initially confused:

- name and placeholder attributes
- placeholder and required attributes
- file and upload input types

Reviewed these concepts using practical examples and Python dictionary analogies.

The previously missed concepts were answered correctly in the final Day 1 examination.

## Topic 7 - CSS Fundamentals

### Concepts Learned

- CSS stands for Cascading Style Sheets.
- CSS controls webpage appearance.
- CSS syntax
- Selectors
- Properties and values
- Inline CSS
- Internal CSS
- External CSS
- Element selectors
- Class selectors
- ID selectors
- Universal selector
- CSS box model
- Flexbox
- CSS Grid
- Responsive design
- Media queries

### CSS Box Model

- Content: Actual element content
- Padding: Space inside the border
- Border: Boundary surrounding the element
- Margin: Space outside the border

### Important CSS Properties

- color
- background-color
- font-family
- font-size
- font-weight
- width
- height
- min-height
- max-width
- margin
- padding
- border
- border-radius
- box-shadow
- box-sizing
- display
- flex-direction
- flex-wrap
- justify-content
- align-items
- gap
- grid-template-columns
- cursor
- transition
- outline
- resize

### Important CSS Selectors

- Element selector: h1
- Class selector: .sidebar
- ID selector: #analyze
- Universal selector: *
- Attribute selector: input[type="text"]
- Pseudo-class: :hover
- Pseudo-class: :focus
- Pseudo-elements: ::before and ::after

### Flexbox Understanding

Flexbox arranges elements along one main axis.

- display: flex enables Flexbox.
- flex-direction: row arranges elements horizontally in the normal writing mode.
- flex-direction: column arranges elements vertically.
- justify-content controls alignment along the main axis.
- align-items controls alignment along the cross axis.
- gap creates spacing between items.
- flex-wrap allows items to wrap onto additional lines.

### CSS Grid Understanding

CSS Grid provides a layout system using rows and columns.

The dashboard uses two columns with a 2:1 distribution of available space on larger screens.

### Practical Implementation

- Created style.css.
- Connected external CSS to index.html.
- Styled page backgrounds and headings.
- Styled buttons and input fields.
- Practiced centering elements.
- Practiced spacing and rounded borders.
- Practiced Flexbox.
- Implemented responsive media queries.

### Assessment

CSS Final Assessment: 12/15 (80%)

### Learning Difficulties

Initially confused:

- flex-direction: column
- margin: 20px auto
- HTML link tag for external CSS

All three concepts were answered correctly in the final Day 1 examination.

## Topic 8 - Professional Dashboard Implementation

### Design Decision

Selected a professional SaaS-style dashboard.

Application Name: ResumeAI

Design Characteristics:

- Light theme
- Blue primary colour
- White dashboard cards
- Light grey workspace background
- Professional sidebar navigation
- Responsive layout
- Clean typography and spacing

### SaaS Understanding

SaaS stands for Software as a Service.

It refers to software delivered as a service, typically through the internet.

The current application uses a SaaS-inspired interface. It is not yet a deployed SaaS service.

### Implementation Steps

- [x] Step 1: Sidebar HTML structure
- [x] Step 2: Main dashboard HTML structure
- [x] Step 3: Professional sidebar CSS
- [x] Step 4: Main workspace CSS
- [x] Step 5: Resume form and insights styling
- [x] Step 6: Mobile responsive design
- [x] Step 7: Complete frontend testing

Implementation Progress: 7/7 (100%)

### Sidebar Navigation

- Overview
- Analyze Resume
- Skill Gaps
- Career Roadmap
- Interview Prep
- Analysis History
- Settings

Only the Analyze Resume section has an implemented section link. Other navigation items are placeholders for future development.

### Resume Analysis Form

Implemented the user interface for:

- Target job role
- PDF and DOCX file selection
- Pasting resume text
- AI processing consent checkbox
- Analyze Resume button

### Insights Panel

Implemented placeholder sections for:

- Resume analysis score
- Skill match
- Missing skills
- Career roadmap
- Analysis status

The score displays "--" before analysis.

No fake AI-generated results are displayed.

### Professional CSS Features

- Flexbox sidebar layout
- CSS Grid dashboard layout
- Rounded cards
- Subtle shadows
- Navigation hover effects
- Active navigation styling
- Dashed file selection container
- Input focus indicators
- Full-width analysis button
- Circular score placeholder
- Consistent form spacing
- Responsive navigation

### Responsive Design

Desktop:

- Screen width above 1100px
- Sidebar on the left
- Analysis and insights cards displayed side by side

Tablet:

- Screen width from 769px to 1100px
- Sidebar on the left
- Dashboard cards stacked vertically

Mobile:

- Screen width of 768px or below
- Navigation moves above the main content
- Navigation links wrap across multiple lines
- Dashboard cards stack vertically

Small Mobile:

- Additional spacing and typography adjustments at 480px or below

### Browser Developer Tools

Learned how to test responsive layouts using browser Developer Tools.

Commands and shortcuts:

- F12: Open Developer Tools
- Ctrl + Shift + M: Toggle device emulation in supported browser Developer Tools

Tested desktop, tablet and mobile viewport sizes.

### Frontend Testing Results

Manual frontend tests reported by the developer:

#### Visual Appearance

- [x] ResumeAI branding and logo visible
- [x] Sidebar navigation aligned
- [x] Dashboard cards styled with spacing
- [x] Text readable and aligned

#### Form Functionality

- [x] Target job role accepts text
- [x] PDF file can be selected
- [x] DOCX file can be selected
- [x] Resume textarea accepts multiple lines
- [x] Consent checkbox works

#### User Experience

- [x] Navigation hover effects work
- [x] Analyze Resume button hover effect works
- [x] Input focus outlines work
- [x] Analyze Resume sidebar link works

#### Responsive Design

- [x] Desktop layout works at 1440px
- [x] Tablet layout works at 1024px
- [x] Mobile layout works at 390px
- [x] No unwanted horizontal scrolling observed

#### Expected Placeholder Behaviour

- [x] Analyze Resume button does not generate fake results
- [x] Insights panel displays Awaiting analysis
- [x] Unimplemented navigation features remain placeholders

Total Tests Passed: 20/20 (100%)

Testing Type: Manual frontend testing

Testing Scope: Visual appearance, input controls, navigation and responsive layout.

Backend functionality and production security have not been tested because they have not been implemented.

## Topic 9 - Day 1 Revision and Final Assessment

### Final Examination

- Total Questions: 25
- Correct Answers: 25
- Incorrect Answers: 0
- Final Examination Score: 100%

### Complete Assessment History

| Assessment | Score | Accuracy |
|---|---:|---:|
| Web fundamentals | 4/4 | 100% |
| Frontend, backend and database | 6/6 | 100% |
| HTTP and APIs | 10/10 | 100% |
| HTML fundamentals | 5/5 | 100% |
| HTML final assessment | 7/10 | 70% |
| CSS final assessment | 12/15 | 80% |
| Day 1 final examination | 25/25 | 100% |
| Total | 69/75 | 92% |

Targeted retests are excluded from the combined assessment score.

### Final Learning Outcome

- All nine Day 1 learning topics completed.
- Improved understanding of web architecture.
- Learned HTML and CSS fundamentals.
- Built a professional static dashboard.
- Implemented responsive layouts.
- Completed manual frontend testing.
- Correctly answered previously missed concepts in the final examination.

Independent coding practice will continue during future development.

## Errors Encountered and Solutions

### Error 1 - Python Not Recognized

Problem:

PowerShell could not find a working Python executable. The python command pointed to a Microsoft Store alias.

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

Activate.ps1 could not run because script execution was disabled.

Solution:

    Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned

Activated the virtual environment again.

Status: Resolved for the current terminal session.

Note:

The process-scoped execution policy expires when the terminal closes.

### Issue 5 - Dashboard Form Spacing

Problem:

Form elements appeared congested and lacked consistent spacing.

Cause:

The main dashboard layout was implemented before the internal form styling.

Solution:

- Applied Flexbox to the form.
- Used flex-direction: column.
- Added gap: 16px.
- Added padding and rounded borders.
- Styled individual form controls.

Status: Resolved according to frontend testing.

### Issue 6 - Responsive Layout

Challenge:

The desktop sidebar and two-column dashboard required adjustments for smaller screens.

Solution:

Implemented CSS media queries at 1100px, 768px and 480px.

Status: Responsive tests passed according to developer confirmation.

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
- Use dummy resume information during frontend testing.
- Validate uploaded files on the server when implementing uploads.
- Hash user passwords when implementing authentication.

These are development security requirements. Most backend security controls are planned and have not yet been implemented.

## Git Ignore Verification

- .venv/ - Ignored
- .env - Ignored
- uploads/resume.pdf - Ignored
- .env.example - Allowed

All four checks passed.

## Current Project Structure

    AI-Resume-Analyzer/
    |
    |-- .git/
    |-- .venv/
    |-- .gitignore
    |-- LICENSE
    |-- README.md
    |-- PROJECT_LOG.md
    |-- index.html
    |-- style.css

### Files Created or Modified

- README.md - Initial repository documentation
- LICENSE - Repository license
- .gitignore - Project-specific exclusions
- .venv/ - Local virtual environment
- PROJECT_LOG.md - Learning and development record
- index.html - Dashboard HTML structure
- style.css - Dashboard styling and responsive design

The .git and .venv directories are local development directories and are not uploaded as ordinary project files.

## Final Environment Verification

- Python version: 3.13.17, verified during initial setup
- pip version: 26.2.2
- Virtual environment: Activated
- Python executable: Verified inside .venv/Scripts/python.exe
- pip installation: Verified inside .venv/Lib/site-packages
- Git branch: main
- Git remote: origin
- Initial setup branch synchronization: Verified by git status

The terminal environment is ready for Flask development.

VS Code interpreter selection was marked completed by the developer in the earlier log. The editor selection was not independently inspected during final verification.

## Current Feature Status

### Implemented

- Professional static dashboard
- Sidebar navigation interface
- Resume analysis form interface
- Target job role input
- PDF and DOCX file selection
- Resume text input
- Consent checkbox interface
- Insights panel interface
- Responsive desktop, tablet and mobile layouts

### Pending

- Flask backend
- Flask templates
- User registration
- User login and logout
- Database integration
- Password hashing
- Session management
- Actual resume upload processing
- Server-side file validation
- PDF and DOCX text extraction
- OpenAI API integration
- AI skill extraction
- Skill gap analysis
- Resume scoring
- Personalized career roadmaps
- Project recommendations
- Interview question generation
- Analysis history
- Backend testing
- Production security
- Website deployment

## Interview Questions and Answers

### What is a virtual environment?

An isolated Python environment that allows each project to maintain its own dependencies and library versions.

### What is pip?

Python's package installer used to install external Python libraries.

### What is .gitignore?

A file containing rules that tell Git which untracked files and directories should be ignored.

### Why should API keys not be committed?

Exposed API keys can be misused, leading to unauthorized access, security issues and unexpected API costs.

### What is the difference between frontend and backend?

Frontend handles the user interface. Backend handles application logic, requests and communication with databases and external services.

### What is the difference between GET and POST?

GET retrieves information. POST submits information to a server for processing.

### What is HTML?

HTML is a markup language used to define the structure and content of webpages.

### What is CSS?

CSS is a stylesheet language used to control webpage appearance and layout.

### What is the difference between id and class?

An ID identifies a unique element within a document. A class can be shared by multiple elements.

### What is the difference between name and placeholder?

The name attribute identifies a form field during submission. The placeholder attribute displays temporary hint text.

### What is semantic HTML?

Semantic HTML uses meaningful elements that describe the purpose of their content, such as main, nav, aside and header.

### What is the difference between margin and padding?

Margin creates space outside an element's border. Padding creates space inside the border.

### What is the difference between Flexbox and CSS Grid?

Flexbox primarily handles one-dimensional layouts. CSS Grid supports two-dimensional layouts involving rows and columns.

### What is responsive web design?

Responsive web design allows webpages to adapt their layout to different screen sizes and devices.

### What is a media query?

A CSS feature that applies styles when specified conditions, such as viewport width, are satisfied.

### What is SaaS?

Software as a Service is a software delivery model in which users access software as a service, typically over the internet.

### How did you make your dashboard responsive?

I used Flexbox, CSS Grid and media queries. The dashboard displays two cards side by side on larger screens and stacks them vertically on smaller screens. On mobile devices, the sidebar navigation moves above the main workspace.

### How did you test your frontend?

I performed 20 manual tests covering visual appearance, form controls, hover effects, navigation, responsive layouts and expected placeholder behaviour.

### Does your resume analyzer currently perform AI analysis?

No. The current version is a static frontend prototype. Flask, resume extraction and AI integration will be implemented in later development stages.

## Day 1 Achievements

- Learning Topics Completed: 9/9
- Dashboard Implementation Steps Completed: 7/7
- Frontend Tests Passed: 20/20
- Final Examination Score: 25/25
- Combined Assessment Score: 69/75
- Combined Assessment Accuracy: 92%
- Responsive Layout Categories Tested: 3

## Day 1 Closing Checklist

- [x] Complete project setup
- [x] Learn HTML fundamentals
- [x] Create first HTML page
- [x] Learn CSS fundamentals
- [x] Design professional dashboard
- [x] Implement responsive design
- [x] Complete frontend testing
- [x] Complete Day 1 revision
- [x] Complete final examination
- [x] Verify Python terminal environment
- [x] Prepare updated project learning log
- [x] Save final updated project learning log
- [x] Stage frontend files and documentation
- [x] Review staged changes
- [x] Commit Day 1 frontend implementation
- [x] Push Day 1 changes to GitHub
- [x] Verify final Git status

### Planned Day 1 Frontend Commit Message

Build responsive ResumeAI dashboard and complete Day 1 documentation

## Next Day Plan

### Day 2 - Flask and Backend Fundamentals

Planned Topics:

1. Introduction to Flask
2. Understanding web frameworks
3. Installing Flask inside the virtual environment
4. Creating the first Flask application
5. Understanding Flask routes
6. Running a local development server
7. Understanding localhost and port numbers
8. Flask templates and static directories
9. Connecting HTML and CSS with Flask
10. Understanding GET and POST requests in Flask
11. Receiving HTML form data using Python
12. Basic backend debugging
13. Practical implementation and assessment
14. Updating PROJECT_LOG.md
15. Committing and pushing Day 2 changes

### Expected Day 2 Project Structure

    AI-Resume-Analyzer/
    |
    |-- .venv/
    |-- templates/
    |   |-- index.html
    |
    |-- static/
    |   |-- css/
    |       |-- style.css
    |
    |-- app.py
    |-- requirements.txt
    |-- .gitignore
    |-- LICENSE
    |-- README.md
    |-- PROJECT_LOG.md

This is a planned structure and has not been implemented yet.

## Overall Project Roadmap

| Day | Objective | Status |
|---|---|---|
| 1 | Web fundamentals and professional frontend | Completed |
| 2 | Flask and backend fundamentals | Pending |
| 3 | Frontend refinement and Flask templates | Pending |
| 4 | Database and user authentication | Pending |
| 5 | Resume upload and text extraction | Pending |
| 6 | OpenAI API integration | Pending |
| 7 | AI analysis and career guidance | Pending |
| 8 | Results dashboard and analysis history | Pending |
| 9 | Security, debugging and testing | Pending |
| 10 | Documentation and interview preparation | Pending |
| 11-12 | Buffer and final improvements | Pending |

## Additional Notes

- Day 1 frontend implementation is complete.
- The application is currently a static frontend prototype.
- No actual resume analysis has been implemented.
- No Flask backend has been implemented.
- No database connection has been established.
- No OpenAI API requests have been made.
- No paid API costs have been incurred.
- Frontend tests are based on developer-reported results.
- Reference tutorial verification is pending.
- Day 1 frontend commit and push completed.
- GitHub repository files verified by the developer.
- Project development will continue with Flask on Day 2.

---

End of Day 1 Learning Record.

---

# Day 2 - Flask and Backend Development Fundamentals

Date: 27 December 2026

Status: Learning, implementation and testing completed.
Documentation and GitHub backup in progress.

## 1. Project Information

- Project Name: AI-Powered Resume Analyzer and Career Guidance
- Application Name: ResumeAI
- Developer: Sai Karthikeya Kataram
- Education: B.Tech CSE (AI with Visual Intelligence)
- Career Goal: AI Engineer
- Internship Target: Within 3 months
- Development Environment: VS Code
- Operating System: Windows
- Version Control: Git and GitHub

GitHub Repository:
https://github.com/SaiKarthikeya-Kataram/AI-Resume-Analyzer

---

## 2. Day 2 Objectives

The primary objective of Day 2 was to convert the static
frontend developed on Day 1 into a functional Flask-based
web application.

The objectives included:

- Understanding Flask and web frameworks.
- Installing Flask inside a virtual environment.
- Creating a Python backend.
- Understanding HTTP requests and responses.
- Creating static and dynamic routes.
- Understanding local development servers.
- Connecting HTML and CSS with Flask.
- Receiving HTML form data.
- Handling uploaded files.
- Implementing backend validation.
- Understanding debugging and exception handling.
- Implementing application logging.
- Creating automated backend tests.
- Completing the Day 2 final examination.
- Maintaining project documentation.
- Backing up project development to GitHub.

---

## 3. Day 2 Learning Progress

| Topic | Description | Status |
|---|---|---|
| 1 | Introduction to Flask | Completed |
| 2 | Understanding web frameworks | Completed |
| 3 | Installing Flask | Completed |
| 4 | Creating first Flask application | Completed |
| 5 | Understanding Flask routes | Completed |
| 6 | Local development server and ports | Completed |
| 7 | Flask templates and static directories | Completed |
| 8 | Connecting HTML and CSS with Flask | Completed |
| 9 | GET and POST requests | Completed |
| 10 | Receiving HTML form data | Completed |
| 11 | Backend debugging and error handling | Completed |
| 12 | Practical implementation and automated testing | Completed |
| 13 | Final revision and examination | Completed |
| 14 | Update PROJECT_LOG.md | In Progress |
| 15 | Commit and push to GitHub | Pending |

Current Progress: 13/15 topics completed.

Percentage: 86.67%

---

# 4. Topic 1 - Introduction to Flask

## Concepts Learned

- Flask is a lightweight Python web framework.
- Flask allows Python to handle HTTP requests.
- Flask connects frontend interfaces with backend logic.
- A browser sends a request to a server.
- Flask processes the request and returns a response.
- Flask can be used to build websites and APIs.
- Flask can integrate with databases and AI services.

## Why Flask Was Selected

- Beginner-friendly.
- Lightweight.
- Flexible project structure.
- Suitable for Python-based applications.
- Supports HTML templates.
- Supports database integration.
- Supports AI API integration.
- Suitable for the current project requirements.

## Assessment

Score: 5/5

Percentage: 100%

Status: Completed.

---

# 5. Topic 2 - Understanding Web Frameworks

## Concepts Learned

- Meaning of a web framework.
- Purpose of reusable development infrastructure.
- Difference between a library and a framework.
- Advantages of using web frameworks.
- Differences between Flask, Django and FastAPI.

## Framework Comparison

| Framework | Description |
|---|---|
| Flask | Lightweight and flexible Python web framework |
| Django | Full-featured framework with built-in authentication and ORM |
| FastAPI | Python framework primarily designed for building APIs |

## Library vs Framework

A library provides functionality that developers call
when required.

A framework provides an application structure and
controls parts of the application execution.

## Assessment

Initial Score: 3/5

Percentage: 60%

Targeted Retest: 2/2

Previously misunderstood concepts:

- Django provides built-in authentication and ORM.
- FastAPI is primarily designed for building APIs.

Both concepts were answered correctly during the retest
and the final examination.

Status: Completed.

---

# 6. Topic 3 - Installing Flask

## Development Environment

- Python Version: 3.13.17
- Virtual Environment: .venv
- Package Installer: pip
- pip Version observed: 26.2.2
- Flask Version: 3.1.3
- Code Editor: VS Code

## Virtual Environment

The project uses an isolated Python virtual environment
to prevent dependency conflicts with other projects.

Virtual environment creation command:

```powershell
py -3.13 -m venv .venv
```

Virtual environment activation:

```powershell
.\.venv\Scripts\Activate.ps1
```

Temporary PowerShell execution policy adjustment,
when required:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Python version verification:

```powershell
python --version
```

Python interpreter verification:

```powershell
python -c "import sys; print(sys.executable)"
```

pip verification:

```powershell
python -m pip --version
```

Flask installation:

```powershell
python -m pip install Flask
```

Flask version verification command:

```powershell
python -m flask --version
```

## Installed Dependencies

The following dependencies were recorded in requirements.txt:

```text
blinker==1.9.0
click==8.5.1
Flask==3.1.3
itsdangerous==2.2.0
Jinja2==3.1.6
MarkupSafe==3.0.4
Werkzeug==3.1.9
```

Dependency recording command used:

```powershell
python -m pip freeze > requirements.txt
```

Recommended dependency recording command for
Windows PowerShell:

```powershell
python -m pip freeze | Set-Content -Encoding ascii requirements.txt
```

Dependency installation on another computer:

```powershell
python -m pip install -r requirements.txt
```

Dependency consistency verification:

```powershell
python -m pip check
```

Flask installation was verified through successful
application execution and automated testing.

Final package consistency verification remains pending.

Status: Completed, with final dependency check pending.

---

# 7. Topic 4 - Creating the First Flask Application

## File Created

app.py

## Initial Flask Application

```python
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "Welcome to ResumeAI!"


if __name__ == "__main__":
    app.run(debug=True)
```

## Concepts Learned

### Flask Import

```python
from flask import Flask
```

Imports the Flask application class.

### Application Instance

```python
app = Flask(__name__)
```

Creates the Flask application instance.

### Route Decorator

```python
@app.route("/")
```

Connects the homepage URL to a Python function.

### View Function

```python
def home():
```

Defines the function that handles the request.

### HTTP Response

```python
return "Welcome to ResumeAI!"
```

Returns a response to the browser.

### Main Guard

```python
if __name__ == "__main__":
```

Ensures that the development server starts when the
Python file is executed directly.

### Development Server

```python
app.run(debug=True)
```

Starts the Flask development server with debugging enabled.

Debug mode is intended only for local development.

## Execution Command

```powershell
python app.py
```

## Local Application URL

http://127.0.0.1:5000

## Practical Result

- Flask server started successfully.
- Correct virtual environment interpreter was used.
- Browser connected to the local server.
- Homepage displayed the expected response.

## Assessment

Score: 6/6

Percentage: 100%

Status: Completed.

---

# 8. Topic 5 - Understanding Flask Routes

## Concepts Learned

- URL routing.
- Static routes.
- Dynamic routes.
- Route parameters.
- Integer route converters.
- View functions.
- HTTP responses.
- HTTP 404 errors.

## Static Route Example

```python
@app.route("/login")
def login():
    return "Login Page"
```

## Dynamic Route Example

```python
@app.route("/user/<name>")
def user(name):
    return f"Welcome, {escape(name)}!"
```

Example URL:

```text
/user/Karthikeya
```

Received parameter:

```python
name = "Karthikeya"
```

## Integer Route Example

```python
@app.route("/history/<int:analysis_id>")
def view_analysis(analysis_id):
    return f"Viewing Resume Analysis ID: {analysis_id}"
```

Example:

```text
/history/101
```

Received parameter:

```python
analysis_id = 101
```

Invalid example:

```text
/history/python
```

Expected response: HTTP 404.

## Routes Implemented

| Route | Method | Purpose |
|---|---|---|
| / | GET | Homepage |
| /login | GET | Login placeholder |
| /analyze | GET, POST | Resume submission and validation |
| /history | GET | Analysis history placeholder |
| /user/<name> | GET | Dynamic user route |
| /history/<int:analysis_id> | GET | Dynamic analysis ID route |

Login and history routes are placeholders.

Authentication, database access and ownership verification
have not been implemented.

## Assessment

Initial Score: 4/8

Percentage: 50%

Initially misunderstood concepts:

- Static routes vs dynamic routes.
- Values received by route parameters.
- Responsibility of view functions.
- Advantages of dynamic routing.

These concepts were revised and answered correctly
during the Day 2 final examination.

Status: Completed.

---

# 9. Topic 6 - Local Development Server and Ports

## Concepts Learned

- Local development server.
- IP addresses.
- Localhost.
- Loopback address.
- Port numbers.
- Development vs production servers.
- Flask debug mode.
- Automatic development server reloading.
- Server request logs.

## Default Local Address

http://127.0.0.1:5000

## Localhost Address

http://localhost:5000

Both normally refer to the local computer.

The separate localhost hostname test was not independently
confirmed during the practical exercise.

## Changing the Port

```python
app.run(debug=True, port=8000)
```

Alternative development URL:

http://127.0.0.1:8000

The application was tested using port 8000 and subsequently
restored to the default port 5000.

## Server Log Example

```text
GET / HTTP/1.1 200
```

Meaning:

- The browser sent a GET request.
- The homepage was requested.
- The server returned a successful HTTP response.

## Favicon Request

```text
GET /favicon.ico HTTP/1.1 404
```

This occurred because a favicon had not been created.

It did not prevent the main application from functioning.

## Security Notes

- Flask development server is not intended for production.
- Interactive debugging must not be exposed publicly.
- Debugger PINs should not be shared.
- Production deployment will require proper configuration.

Status: Completed.

---

# 10. Topic 7 - Flask Templates and Static Directories

## Concepts Learned

- Flask template directory.
- Static file directory.
- Separation of frontend and backend files.
- HTML template rendering.
- CSS file serving.
- Jinja2 template engine.

## Previous Project Structure

```text
AI-Resume-Analyzer/
    index.html
    style.css
```

## Updated Project Structure

```text
AI-Resume-Analyzer/
    templates/
        index.html
    static/
        css/
            style.css
    app.py
```

## File Changes

- index.html moved into templates/.
- style.css moved into static/css/.
- Flask backend retained in the root project directory.

## Purpose of templates/

Stores HTML templates that Flask renders.

## Purpose of static/

Stores static resources such as:

- CSS files.
- JavaScript files.
- Images.
- Icons.
- Fonts.

Status: Completed.

---

# 11. Topic 8 - Connecting HTML and CSS with Flask

## Concepts Learned

- render_template().
- url_for().
- Jinja2 expressions.
- Jinja2 conditions.
- Jinja2 loops.
- Dynamic template rendering.
- Static resource URL generation.

## Flask Import

```python
from flask import Flask, render_template
```

## Homepage Route

```python
@app.route("/")
def home():
    return render_template("index.html")
```

## CSS Connection

The original CSS link:

```html
<link rel="stylesheet" href="style.css">
```

Was replaced with:

```html
<link rel="stylesheet"
      href="{{ url_for('static', filename='css/style.css') }}">
```

## Jinja2 Examples

Displaying a variable:

```html
<h1>{{ username }}</h1>
```

Conditional statement:

```html
{% if username %}
    <p>Welcome, {{ username }}</p>
{% endif %}
```

Loop:

```html
{% for skill in skills %}
    <p>{{ skill }}</p>
{% endfor %}
```

These Jinja2 examples were studied as learning exercises.

## Practical Result

- Flask successfully rendered the HTML dashboard.
- CSS loaded from the static directory.
- Day 1 responsive frontend was connected to Flask.
- Browser displayed the existing dashboard.
- Server logs confirmed successful static CSS requests.

Status: Completed.

---

# 12. Topic 9 - GET and POST Requests

## Concepts Learned

- HTTP GET method.
- HTTP POST method.
- Request body.
- Query parameters.
- Form submission.
- Request methods.
- Multipart form data.
- HTML form action.
- Submit buttons.

## GET Request

GET is commonly used to retrieve information.

Example:

```python
@app.route("/analyze", methods=["GET"])
def analyze():
    return "GET request received successfully!"
```

## POST Request

POST is commonly used to submit information to a server.

Example:

```python
@app.route("/analyze", methods=["POST"])
def analyze():
    return "POST request received successfully!"
```

## Combined GET and POST Route

```python
@app.route("/analyze", methods=["GET", "POST"])
def analyze():
    if request.method == "POST":
        return "POST request received successfully!"

    return "GET request received successfully!"
```

## HTML Form Connection

```html
<form action="{{ url_for('analyze') }}"
      method="POST"
      enctype="multipart/form-data">
```

## Submit Button

```html
<button type="submit" class="analyze-btn">
    Analyze Resume
</button>
```

## Important Attributes

| Attribute | Purpose |
|---|---|
| action | Specifies the form submission destination |
| method | Specifies the HTTP method |
| enctype | Specifies the form encoding |
| name | Determines the submitted field key |
| required | Enables browser-side required-field validation |

## Multipart Form Data

```html
enctype="multipart/form-data"
```

Allows the browser to submit files and other form fields.

## Practical Verification

The following successful POST request was observed
in the Flask server logs:

```text
POST /analyze HTTP/1.1 200
```

The frontend successfully communicated with the backend.

Status: Completed.

---

# 13. Topic 10 - Receiving HTML Form Data

## Concepts Learned

- Flask request object.
- request.form.
- request.files.
- request.args.
- request.get_json().
- HTML name attributes.
- Dictionary-like form data.
- Default values.
- String trimming.
- FileStorage objects.
- Checkbox values.
- Backend validation.

## Receiving Target Job Role

```python
role = request.form.get("role", "").strip()
```

Explanation:

- request.form receives text-based form fields.
- get() retrieves the requested field.
- An empty string is used if the field is missing.
- strip() removes surrounding whitespace.

## Receiving Resume Text

```python
resume_text = request.form.get("resume_text", "").strip()
```

Receives resume content entered into the textarea.

## Receiving Uploaded Files

```python
resume_file = request.files.get("resume")
```

Receives the uploaded file as a FileStorage object.

## Checking File Availability

```python
has_file = bool(resume_file and resume_file.filename)
```

Checks whether a file object and filename are available.

## Receiving User Consent

```python
consent = request.form.get("consent") == "on"
```

For the current HTML checkbox:

- Checked: the submitted value is "on".
- Unchecked: the field is normally absent.

The expression converts this into a Boolean value.

## HTML Escaping

```python
from markupsafe import escape
```

Example:

```python
escape(role)
```

Escapes HTML-sensitive characters before user input is
displayed in the HTML response.

This helps prevent HTML injection in the current response
context.

---

## 13.1 Backend Validation Rules

### Rule 1 - Target Job Role Required

```python
if not role:
    return "Error: Please enter your target job role.", 400
```

Prevents missing or whitespace-only job roles.

### Rule 2 - User Consent Required

```python
if not consent:
    return "Error: Please provide your consent.", 400
```

Rejects submissions without consent.

### Rule 3 - Resume Input Required

```python
if not resume_text and not has_file:
    return "Error: Please upload or paste your resume.", 400
```

Requires at least one resume input method.

### Rule 4 - Prevent Duplicate Input

```python
if resume_text and has_file:
    return "Error: Please choose only one resume input method.", 400
```

The current design accepts either pasted resume text or
an uploaded resume, but not both in the same request.

### Rule 5 - File Extension Validation

```python
if not filename.lower().endswith((".pdf", ".docx")):
    return "Error: Only PDF and DOCX files are allowed.", 400
```

Accepts PDF and DOCX filename extensions.

Important limitation:

File extension validation does not verify actual document
contents.

Actual PDF and DOCX parsing and content validation will be
implemented during a later development phase.

### Rule 6 - Maximum Request Size

```python
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024
```

Limits the total request size to 5 MiB.

This includes the uploaded file, form fields and multipart
encoding overhead.

Oversized requests receive HTTP 413.

---

## 13.2 Manual Backend Validation Testing

| Test | Result |
|---|---|
| Valid pasted resume | Passed |
| PDF submission | Passed |
| DOCX submission | Passed |
| Whitespace-only target role | Passed |
| Missing resume | Passed |
| Duplicate resume input | Passed |
| Unsupported file extension | Passed |
| Oversized request | Passed |
| Missing user consent | Passed |

Total Manual Tests: 9

Passed: 9

Failed: 0

Success Rate: 100%

These results were reported by the developer.

Automated verification of the implemented validation rules
was subsequently performed in Topic 12.

## Assessment

Score: 12/12

Percentage: 100%

Status: Completed.

---

# 14. Topic 11 - Backend Debugging and Error Handling

## Concepts Learned

- Debugging process.
- Syntax errors.
- Runtime errors.
- Logical errors.
- Python exceptions.
- Reading tracebacks.
- Flask error handlers.
- Application logging.
- Logging levels.
- Secure logging practices.

## Error Categories

### Syntax Error

Occurs when Python code violates Python syntax rules.

### Runtime Error

Occurs when an exception is raised during execution.

### Logical Error

Occurs when the program runs but produces an incorrect
result or behaviour.

## Common Errors Studied

- SyntaxError
- NameError
- TypeError
- ValueError
- ModuleNotFoundError
- TemplateNotFound
- HTTP 400
- HTTP 404
- HTTP 405
- HTTP 413
- HTTP 500

## Reading Tracebacks

The debugging process includes:

1. Read the final exception message.
2. Identify the exception type.
3. Locate the relevant project file.
4. Identify the affected line number.
5. Understand the cause.
6. Apply a targeted correction.
7. Test the application again.

---

## 14.1 Python Exception Handling

```python
try:
    result = 10 / 2

except ZeroDivisionError:
    print("Cannot divide by zero.")

else:
    print(result)

finally:
    print("Execution completed.")
```

Concepts:

- try: Executes potentially failing code.
- except: Handles matching exceptions.
- else: Executes when the try block succeeds.
- finally: Executes when leaving the block.

Avoid using bare except statements that silently hide
unexpected errors.

These exception-handling concepts were studied through
examples. Specific resume parsing and API exception
handling will be added later.

---

## 14.2 HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | OK |
| 400 | Bad Request |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 413 | Content Too Large |
| 500 | Internal Server Error |

---

## 14.3 Flask Error Handlers

### HTTP 404

```python
@app.errorhandler(404)
def page_not_found(error):
    return "Error: Page not found.", 404
```

### HTTP 405

```python
@app.errorhandler(405)
def method_not_allowed(error):
    return "Error: HTTP method not allowed.", 405
```

### HTTP 413

```python
@app.errorhandler(413)
def request_too_large(error):
    app.logger.warning("Request size limit exceeded")
    return "Error: Request size must not exceed 5 MB.", 413
```

### HTTP 500

```python
@app.errorhandler(500)
def internal_server_error(error):
    return "Error: Something went wrong. Please try again later.", 500
```

The custom 500 response was verified through automated
testing with debug exception propagation disabled.

Future improvement:

Preserve the original HTTP Allow header when customizing
the 405 response.

---

## 14.4 Application Logging

Logging records important application events.

```python
import logging
```

Logging configuration:

```python
app.logger.setLevel(logging.INFO)
```

## Logging Levels

| Level | Numeric Value | Purpose |
|---|---|---|
| DEBUG | 10 | Detailed debugging information |
| INFO | 20 | Normal application events |
| WARNING | 30 | Potential problems or rejected requests |
| ERROR | 40 | Application errors |
| CRITICAL | 50 | Severe application failures |

The selected logging level acts as a minimum threshold.

With INFO configured:

- DEBUG is filtered out.
- INFO is processed.
- WARNING is processed.
- ERROR is processed.
- CRITICAL is processed.

## Logging Implemented

Successful validation:

```python
app.logger.info("Resume validation successful")
```

Missing target role:

```python
app.logger.warning("Missing target job role")
```

Missing consent:

```python
app.logger.warning("User consent missing")
```

Missing resume:

```python
app.logger.warning("Resume input missing")
```

Duplicate resume input:

```python
app.logger.warning("Duplicate resume input")
```

Unsupported file extension:

```python
app.logger.warning("Unsupported file extension")
```

Oversized request:

```python
app.logger.warning("Request size limit exceeded")
```

## Secure Logging Practices

The application should not intentionally log:

- Passwords.
- API keys.
- Authentication tokens.
- Complete resume contents.
- Personal contact information.
- Sensitive user information.

Production logging and error-reporting security will
require additional review.

---

## 14.5 Debugging Practical Tests

| Test | Result |
|---|---|
| Updated backend code | Completed |
| Flask server execution | Passed |
| Successful submission INFO log | Passed |
| Invalid submission WARNING log | Passed |
| Custom HTTP 404 response | Passed |
| Custom HTTP 405 response | Passed |

Total Practical Checks: 6

Completed Successfully: 6

Results were reported by the developer.

## Assessments

Initial Assessment: 5/5

Final Assessment: 13/15

First Targeted Retest: 0/2

Final Understanding Check: 2/2

Previously misunderstood concepts:

- Logging threshold behaviour.
- Difference between file extensions and actual contents.

Both concepts were subsequently answered correctly in
the final understanding check and final examination.

Status: Completed.

---

# 15. Topic 12 - Automated Backend Testing

## Concepts Learned

- Manual testing.
- Automated testing.
- Regression testing.
- Python unittest module.
- TestCase classes.
- Test discovery.
- Test setup.
- Test cleanup.
- Assertions.
- Flask test client.
- Simulated HTTP requests.
- In-memory files.
- Mocking.
- Automated error-handler testing.

## New Folder Created

```text
tests/
```

## New File Created

```text
tests/test_app.py
```

## Testing Framework

Python's built-in unittest module was selected.

No additional testing dependency was required.

## Imports Used

```python
import unittest
import io
from unittest.mock import patch
from app import app
```

## Test Class

```python
class TestResumeAI(unittest.TestCase):
```

Provides access to Python unittest testing functionality.

## Test Setup

```python
def setUp(self):
    self.original_config = app.config.copy()

    app.config.update(
        TESTING=True,
        DEBUG=False,
        PROPAGATE_EXCEPTIONS=False
    )

    self.client = app.test_client()
```

Prepares the Flask application before each test.

## Test Cleanup

```python
def tearDown(self):
    app.config.update(self.original_config)
```

Restores the saved application configuration after
each test.

## Flask Test Client

```python
self.client = app.test_client()
```

Simulates requests without requiring a running Flask
development server.

## Assertions

```python
self.assertEqual(response.status_code, 200)
```

Checks whether the actual value equals the expected value.

```python
self.assertIn(b"Validation successful", response.data)
```

Checks whether expected content exists in the response.

```python
self.assertNotIn(b"<b>Test", response.data)
```

Checks that unwanted content is absent.

## In-Memory File Testing

```python
io.BytesIO(b"Sample data")
```

Creates an in-memory binary stream that can simulate
an uploaded file.

The sample bytes are not actual PDF or DOCX documents.

These tests currently verify extension acceptance and
request handling only.

## Mocking

```python
with patch(
    "app.render_template",
    side_effect=RuntimeError("Simulated error")
):
    response = self.client.get("/")
```

Temporarily replaces the template-rendering function
with a simulated failure.

This allows the HTTP 500 handler to be tested without
permanently modifying the application.

---

## 15.1 Automated Test Results

| No. | Test | Result |
|---|---|---|
| 1 | Homepage | Passed |
| 2 | Login placeholder route | Passed |
| 3 | History placeholder route | Passed |
| 4 | Dynamic user route | Passed |
| 5 | Dynamic analysis ID | Passed |
| 6 | Invalid analysis ID | Passed |
| 7 | GET analysis route | Passed |
| 8 | Valid pasted resume | Passed |
| 9 | Missing job role | Passed |
| 10 | Missing consent | Passed |
| 11 | Missing resume | Passed |
| 12 | PDF extension acceptance | Passed |
| 13 | DOCX extension acceptance | Passed |
| 14 | Unsupported file extension | Passed |
| 15 | Duplicate resume input | Passed |
| 16 | Oversized request | Passed |
| 17 | Custom HTTP 404 handler | Passed |
| 18 | Custom HTTP 405 handler | Passed |
| 19 | Custom HTTP 500 handler | Passed |
| 20 | HTML escaping | Passed |

## Testing Command

```powershell
python -m unittest discover -s tests -v
```

## Verified Terminal Result

```text
Ran 20 tests in 0.131s

OK
```

## Test Execution Summary

- Total Tests: 20
- Passed: 20
- Failed: 0
- Success Rate: 100%
- Execution Time: 0.131 seconds
- Verification Date: 27 December 2026

The actual terminal output was reviewed and all
20 automated tests passed successfully.

## Expected Error Traceback

During the HTTP 500 test, the following exception
was intentionally generated:

```text
RuntimeError: Simulated error
```

This was an expected part of the automated test.

The custom error response was successfully verified.

The test passed and no correction was required for
the simulated exception.

## Testing Limitations

- Passing all tests does not guarantee a bug-free application.
- Full code coverage has not been measured.
- Actual PDF and DOCX contents are not validated.
- Authentication is not implemented.
- Database integration is not implemented.
- AI analysis is not implemented.
- Production security has not been fully evaluated.
- Additional tests will be required as features are added.

Status: Completed.

---

# 16. Topic 13 - Final Revision and Examination

## Topics Revised

- Flask fundamentals.
- Web frameworks.
- Virtual environments.
- Dependency management.
- Flask application structure.
- Static and dynamic routes.
- Local development servers.
- Port numbers.
- HTML templates.
- Static files.
- Jinja2.
- HTTP methods.
- HTML form handling.
- File uploads.
- User consent.
- Backend validation.
- HTTP status codes.
- Debugging.
- Exception handling.
- Logging.
- HTML escaping.
- Automated testing.
- Mocking.

## Final Examination

Total Questions: 30

Correct Answers: 30

Incorrect Answers: 0

Unanswered Questions: 0

Final Score: 30/30

Percentage: 100%

Target Score: 90%

Target Achieved: Yes

## Final Examination Answers

```text
1. B
2. C
3. D
4. A
5. B
6. C
7. D
8. B
9. A
10. C
11. B
12. D
13. A
14. B
15. C
16. B
17. D
18. A
19. C
20. B
21. D
22. A
23. C
24. B
25. D
26. A
27. C
28. B
29. A
30. D
```

All answers were verified as correct.

Status: Completed.

---

# 17. Day 2 Academic Performance

| Assessment | Score | Percentage |
|---|---|---|
| Introduction to Flask | 5/5 | 100% |
| Web frameworks | 3/5 | 60% |
| First Flask application | 6/6 | 100% |
| Flask routes | 4/8 | 50% |
| Receiving form data | 12/12 | 100% |
| Debugging initial assessment | 5/5 | 100% |
| Debugging final assessment | 13/15 | 86.67% |
| Final examination | 30/30 | 100% |

## Overall Day 2 Score

Total Marks: 86

Marks Obtained: 78

Incorrect Answers: 8

Overall Percentage: 90.70%

Targeted retests are recorded separately and excluded
from the cumulative score.

## Combined Academic Performance

| Day | Marks | Percentage |
|---|---|---|
| Day 1 | 69/75 | 92.00% |
| Day 2 | 78/86 | 90.70% |
| Combined | 147/161 | 91.30% |

## Concepts Improved

- Difference between Flask, Django and FastAPI.
- Static and dynamic routes.
- Dynamic route parameters.
- View functions.
- HTML form name attributes.
- Logging thresholds.
- File extensions vs actual file contents.

All previously identified misunderstandings were
answered correctly in the final examination.

---

# 18. Day 2 Practical Performance

| Category | Completed | Total |
|---|---|---|
| Manual backend validation | 9 | 9 |
| Debugging practical checks | 6 | 6 |
| Automated backend tests | 20 | 20 |

Total Successful Checks: 35/35

Success Rate: 100%

The manual and automated checks overlap in functionality.

The manual results were reported by the developer.

The automated results were verified from actual
terminal output.

---

# 19. Current Project Structure

```text
AI-Resume-Analyzer/
|
|-- .venv/
|
|-- static/
|   |-- css/
|       |-- style.css
|
|-- templates/
|   |-- index.html
|
|-- tests/
|   |-- test_app.py
|
|-- .gitignore
|-- app.py
|-- LICENSE
|-- PROJECT_LOG.md
|-- README.md
|-- requirements.txt
```

## File Responsibilities

| File | Responsibility |
|---|---|
| app.py | Flask backend, routes, validation, logging and error handling |
| templates/index.html | ResumeAI dashboard and submission form |
| static/css/style.css | Website styling and responsive design |
| tests/test_app.py | Automated backend tests |
| requirements.txt | Python dependency versions |
| .gitignore | Excludes private and unnecessary files |
| PROJECT_LOG.md | Learning and development documentation |
| README.md | Public project introduction |
| LICENSE | Project licensing information |

---

# 20. Current Application Architecture

```text
User Browser
     |
     v
HTML and CSS Dashboard
     |
     v
HTTP GET and POST Requests
     |
     v
Flask Backend (app.py)
     |
     |-- Routing
     |-- Form Handling
     |-- File Request Handling
     |-- Input Validation
     |-- Consent Validation
     |-- Request Size Validation
     |-- HTML Escaping
     |-- Logging
     |-- Error Handling
     |
     v
HTTP Response
     |
     v
User Browser
```

Automated testing:

```text
Python unittest
     |
     v
Flask Test Client
     |
     v
Flask Backend
     |
     v
Assertions
     |
     v
Test Results
```

Future integrations:

```text
Flask Backend
     |
     |-- User Authentication
     |-- SQLAlchemy
     |-- TiDB Database
     |-- PDF and DOCX Extraction
     |-- OpenAI API
     |-- Resume Analysis Engine
     |-- Career Guidance Engine
     |-- Analysis History
```

Future integrations are not yet implemented.

---

# 21. Features Implemented

## Frontend

- Professional SaaS-style dashboard.
- ResumeAI branding.
- Responsive sidebar navigation.
- Target job role input.
- Resume file selection.
- Pasted resume textarea.
- User consent checkbox.
- Resume submission button.
- Placeholder analysis insights.

## Backend

- Flask application.
- Homepage route.
- Login placeholder route.
- Resume analysis submission route.
- Analysis history placeholder route.
- Dynamic user route.
- Dynamic integer analysis route.
- HTML template rendering.
- Static CSS serving.
- GET request handling.
- POST request handling.
- Form data reception.
- Uploaded file reception.
- User consent reception.
- Required role validation.
- Required resume validation.
- Duplicate input prevention.
- File extension validation.
- Maximum request size validation.
- HTML escaping.
- Application logging.
- Custom HTTP 404 handler.
- Custom HTTP 405 handler.
- Custom HTTP 413 handler.
- Custom HTTP 500 handler.

## Testing

- Python unittest integration.
- Flask test client integration.
- Automated route tests.
- Automated validation tests.
- Simulated file upload tests.
- Automated error-handler tests.
- HTML escaping test.
- Mocked internal server error test.
- 20 successful automated tests.

---

# 22. Problems Encountered and Solutions

## Problem 1 - PowerShell Activation Restriction

Problem:

PowerShell execution policy can prevent virtual
environment activation.

Solution:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

The adjustment applies only to the current PowerShell
process.

The virtual environment was successfully activated.

## Problem 2 - Dynamic Route Placement

Problem:

A dynamic route was initially placed inside the main
execution block after app.run().

Solution:

Moved route definitions above the main guard and
development server startup.

Result:

Dynamic routes worked successfully.

## Problem 3 - Incorrect Static Folder Location

Problem:

The static directory was initially created inside
the templates directory.

Solution:

Moved static/ to the project root.

Correct structure:

```text
templates/
static/
app.py
```

Result:

Flask's expected directory structure was restored.

## Problem 4 - CSS Not Loading

Problem:

The browser requested the old style.css location.

Solution:

Updated the HTML stylesheet link:

```html
<link rel="stylesheet"
      href="{{ url_for('static', filename='css/style.css') }}">
```

Result:

Flask successfully served the stylesheet.

## Problem 5 - Connection Refused

Problem:

The browser could not connect to the local Flask server.

Solution:

Restarted the development server:

```powershell
python app.py
```

Result:

Browser connection restored.

## Problem 6 - Form Submission Button

Problem:

The original frontend button did not submit the form.

Solution:

Changed the button type to submit and connected the
form action to the Flask analyze route.

Result:

Successful POST request verified in server logs.

## Problem 7 - Unsafe Display of User Input

Problem:

Displaying user-controlled input directly in an HTML
response can introduce HTML injection vulnerabilities.

Solution:

Imported and applied MarkupSafe escape().

Result:

HTML escaping was verified through automated testing.

## Problem 8 - Missing Favicon

Problem:

The browser requested favicon.ico and received HTTP 404.

Solution:

Identified that a favicon had not been implemented.

No functional backend correction was required.

A favicon may be added during frontend improvements.

## Problem 9 - Simulated HTTP 500 Traceback

Observation:

An intentional RuntimeError appeared during automated
testing.

Explanation:

The mocking test deliberately simulated an internal
server failure.

Result:

The custom HTTP 500 response passed the test.

No correction was required.

---

# 23. Important Commands Learned

## Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

## Python Version

```powershell
python --version
```

## Python Interpreter

```powershell
python -c "import sys; print(sys.executable)"
```

## Install Flask

```powershell
python -m pip install Flask
```

## Check Flask Version

```powershell
python -m flask --version
```

## Record Dependencies

```powershell
python -m pip freeze | Set-Content -Encoding ascii requirements.txt
```

## Install Project Dependencies

```powershell
python -m pip install -r requirements.txt
```

## Verify Dependencies

```powershell
python -m pip check
```

## Run Flask Application

```powershell
python app.py
```

## Stop Flask Application

```text
Ctrl + C
```

## Test Unsupported HTTP Method

```powershell
curl.exe -i -X POST http://127.0.0.1:5000/
```

## Run Automated Tests

```powershell
python -m unittest discover -s tests -v
```

## Check Git Status

```powershell
git status
```

## Review Git Changes

```powershell
git diff
```

## Stage Project Changes

```powershell
git add -A
```

## Review Staged Changes

```powershell
git diff --cached --stat
```

## Commit Project Changes

```powershell
git commit -m "Build Flask backend with validation and automated tests"
```

## Push Changes

```powershell
git push origin main
```

Day 2 commit and push commands are planned and have
not yet been confirmed as executed.

---

# 24. Security Practices Implemented

- Isolated Python virtual environment.
- Backend validation of required fields.
- Backend validation of user consent.
- Preliminary file extension validation.
- Maximum request size restriction.
- Duplicate resume input prevention.
- HTML escaping for displayed user-controlled values.
- Generic custom internal server error response.
- Application logs that avoid intentionally recording
  complete resume contents or credentials.
- Git ignore rules for private files and environment files.

## Security Practices Pending

- Actual uploaded document content validation.
- Secure file processing.
- Password hashing.
- User authentication.
- Secure session management.
- CSRF protection.
- Database access authorization.
- Analysis ownership verification.
- API key management.
- Rate limiting.
- Production server configuration.
- Production logging review.
- Comprehensive security testing.

---

# 25. Current Technology Stack

| Technology | Purpose | Status |
|---|---|---|
| Python | Backend programming | Implemented |
| HTML | Website structure | Implemented |
| CSS | Website design | Implemented |
| Flask | Web framework | Implemented |
| Jinja2 | HTML template rendering | Implemented |
| MarkupSafe | HTML escaping | Implemented |
| unittest | Automated testing | Implemented |
| Git | Version control | Implemented |
| GitHub | Remote repository | Implemented |
| JavaScript | Frontend interaction | Pending |
| SQL | Database queries | Pending |
| SQLAlchemy | Database ORM | Pending |
| PyMySQL | Database driver | Pending |
| TiDB | Database storage | Pending |
| pypdf | PDF extraction | Pending |
| python-docx | DOCX extraction | Pending |
| OpenAI API | AI-powered analysis | Pending |

---

# 26. Interview Preparation

## Question 1

What is Flask?

Answer:

Flask is a lightweight Python web framework used to
build web applications and APIs. It provides routing,
request handling, template rendering and integration
with other Python libraries.

## Question 2

Why did you choose Flask?

Answer:

I selected Flask because it is lightweight, flexible
and suitable for building a Python-based AI application.
It also allowed me to understand backend development
fundamentals without introducing unnecessary complexity.

## Question 3

What is the difference between GET and POST?

Answer:

GET is commonly used to retrieve information from a
server, while POST is commonly used to submit information
for processing.

## Question 4

What is a Flask route?

Answer:

A Flask route connects a URL pattern to a Python view
function that handles requests and returns responses.

## Question 5

What is a dynamic route?

Answer:

A dynamic route accepts variable values as part of the
URL and passes them to the associated view function.

## Question 6

How did you connect your frontend with Flask?

Answer:

I moved my HTML into the templates directory and CSS
into the static directory. I used render_template()
to render the HTML and url_for() to generate the CSS URL.

## Question 7

How does Flask receive form data?

Answer:

Flask receives text-based form fields through
request.form and uploaded files through request.files.

## Question 8

Why is backend validation necessary?

Answer:

Frontend validation can be bypassed. Backend validation
ensures that the server checks incoming information
before processing it.

## Question 9

How do you validate resume submissions?

Answer:

The current backend checks the target job role, user
consent, resume availability, duplicate input, allowed
file extensions and maximum request size.

Actual document content validation will be implemented
during the resume extraction phase.

## Question 10

What is the difference between HTTP 400 and HTTP 500?

Answer:

HTTP 400 indicates a bad or invalid client request.
HTTP 500 indicates an unexpected internal server error.

## Question 11

What is application logging?

Answer:

Application logging records important events, warnings
and errors to help developers understand application
behaviour and debug problems.

## Question 12

What is automated testing?

Answer:

Automated testing uses code to verify application
behaviour against expected results without repeating
every test manually.

## Question 13

How did you test your Flask application?

Answer:

I used Python's unittest module and Flask's test client
to simulate HTTP requests and verify response codes,
validation rules and error handling.

I implemented 20 automated tests, and all 20 passed.

## Question 14

What is mocking?

Answer:

Mocking temporarily replaces an object or function
during testing so that specific behaviour can be
simulated.

I used mocking to simulate an internal server error
and verify the custom HTTP 500 response.

## Question 15

What is a virtual environment?

Answer:

A virtual environment isolates a project's Python
dependencies from other Python projects and installations.

## Question 16

What is requirements.txt?

Answer:

requirements.txt records project dependencies so that
another developer can install the required Python
packages and reproduce the development environment.

## Question 17

How do you protect user input displayed in HTML?

Answer:

I use MarkupSafe escape() for user-controlled values
displayed in the current HTML responses. This helps
prevent HTML-sensitive characters from being interpreted
as executable markup.

## Question 18

Is checking a file extension sufficient for security?

Answer:

No. A filename extension does not prove that the file
contains a valid document. Actual document parsing,
content validation and secure processing are required.

## Question 19

Is your project currently production-ready?

Answer:

No. The current version is a functional development
prototype with a connected frontend, Flask backend,
validation and automated tests.

Authentication, database integration, AI functionality
and additional security controls are still pending.

## Question 20

What did you achieve during Day 2?

Answer:

I converted my static frontend into a Flask-based
application, implemented routing, form handling,
backend validation, logging and custom error handling.

I also created an automated test suite containing
20 tests, all of which passed successfully.

---

# 27. Current Project Achievements

- Successfully connected frontend and backend.
- Created a functional Flask application.
- Implemented six route patterns.
- Implemented HTML form submission.
- Received target job roles through Python.
- Received pasted resume text.
- Received uploaded file objects.
- Implemented user consent checks.
- Implemented backend input validation.
- Implemented preliminary file extension checks.
- Implemented maximum request size validation.
- Implemented HTML escaping.
- Implemented application logging.
- Implemented custom HTTP error handlers.
- Created 20 automated backend tests.
- Achieved a 100% automated test success rate.
- Achieved 100% in the Day 2 final examination.
- Achieved 90.70% in overall Day 2 assessments.
- Achieved 91.30% across Day 1 and Day 2 assessments.

---

# 28. Features Pending Implementation

## Frontend Improvements

- Improved validation feedback inside the dashboard.
- Dedicated login page.
- Registration page.
- Analysis result interface.
- Skill gap interface.
- Career roadmap interface.
- Interview preparation interface.
- Analysis history interface.
- Functional navigation.
- Loading indicators.
- Additional responsive testing.

## Database

- SQL fundamentals.
- SQLAlchemy fundamentals.
- TiDB database configuration.
- Database connection.
- User model.
- Analysis model.
- Database relationships.
- Database queries.
- Analysis history storage.

## Authentication

- User registration.
- Password hashing.
- Login.
- Logout.
- Session management.
- Protected routes.
- User-specific analysis access.

## Resume Processing

- PDF content extraction.
- DOCX content extraction.
- Actual file content validation.
- Empty document detection.
- Invalid document handling.
- Resume text preprocessing.
- Secure document processing.

## Artificial Intelligence

- OpenAI API integration.
- Environment variable configuration.
- Secure API key handling.
- Prompt engineering.
- Structured JSON responses.
- Skill extraction.
- Skill gap analysis.
- Resume-to-role matching.
- Career roadmap generation.
- Project recommendations.
- Interview question generation.
- AI response validation.
- API error handling.
- API cost management.

## Final Project Preparation

- Expanded automated tests.
- Security testing.
- Production deployment.
- README improvements.
- Architecture documentation.
- Screenshots.
- Resume project description.
- GitHub portfolio preparation.
- Interview preparation.

---

# 29. Project Cost Tracking

| Component | Cost Incurred |
|---|---|
| Python | Rs. 0 |
| Flask | Rs. 0 |
| VS Code | Rs. 0 |
| Git | Rs. 0 |
| GitHub project repository | Rs. 0 |
| Automated testing | Rs. 0 |
| OpenAI API usage | Rs. 0 |

Total Project-Specific Expenditure Recorded: Rs. 0

No paid AI API requests have been made.

Future AI API usage and hosting may introduce costs.

Existing hardware, internet and subscription expenses
are excluded from this project-specific record.

---

# 30. Day 2 Git and GitHub Record

Repository:

https://github.com/SaiKarthikeya-Kataram/AI-Resume-Analyzer

Current Branch: main

## Day 2 Files Created

- app.py
- requirements.txt
- tests/test_app.py

## Day 2 Files Relocated and Updated

- index.html moved to templates/index.html.
- style.css moved to static/css/style.css.

## Documentation Updated

- PROJECT_LOG.md

## Planned Commit Message

```text
Build Flask backend with validation and automated tests
```

## Git Status

Day 2 changes have not yet been confirmed as committed
or pushed to GitHub.

Final Git status verification is pending.

---

# 31. Day 2 Closing Checklist

- [x] Verify existing project workspace
- [x] Activate virtual environment
- [x] Verify Python interpreter
- [x] Install Flask
- [x] Create requirements.txt
- [x] Understand Flask fundamentals
- [x] Understand web frameworks
- [x] Create Flask application
- [x] Implement static routes
- [x] Implement dynamic routes
- [x] Understand local server and ports
- [x] Create templates directory
- [x] Create static directory
- [x] Connect HTML with Flask
- [x] Connect CSS with Flask
- [x] Understand GET and POST requests
- [x] Connect HTML form with Flask
- [x] Receive target job role
- [x] Receive pasted resume text
- [x] Receive uploaded file objects
- [x] Receive user consent
- [x] Implement backend validation
- [x] Implement file extension validation
- [x] Implement request size validation
- [x] Implement HTML escaping
- [x] Understand debugging
- [x] Understand exception handling
- [x] Implement application logging
- [x] Implement custom error handlers
- [x] Complete manual backend testing
- [x] Create automated testing folder
- [x] Create automated testing file
- [x] Execute automated tests
- [x] Verify 20/20 automated tests passed
- [x] Complete final revision
- [x] Complete final examination
- [x] Achieve final examination score of 30/30
- [x] Prepare complete Day 2 documentation
- [x] Save Day 2 documentation in PROJECT_LOG.md
- [x] Verify requirements.txt encoding and dependencies
- [x] Complete final Git status review
- [ ] Stage Day 2 project changes
- [ ] Review staged changes
- [ ] Commit Day 2 implementation
- [ ] Push Day 2 changes to GitHub
- [ ] Verify GitHub repository files
- [ ] Verify final clean Git status

---

# 32. Updated Overall Project Roadmap

| Day | Objective | Status |
|---|---|---|
| 1 | Web fundamentals and professional frontend | Completed |
| 2 | Flask and backend fundamentals | Implementation and testing completed |
| 3 | Professional interface improvements and application design | Pending |
| 4 | Database and user authentication | Pending |
| 5 | PDF and DOCX resume extraction | Pending |
| 6 | OpenAI API integration | Pending |
| 7 | AI resume analysis and career guidance | Pending |
| 8 | Analysis dashboard and history | Pending |
| 9 | Security improvements and comprehensive testing | Pending |
| 10 | Documentation, resume preparation and interview preparation | Pending |
| 11 | Buffer and improvements | Pending |
| 12 | Final improvements and project review | Pending |

The roadmap may be adjusted depending on learning
requirements and implementation complexity.

---

# 33. Day 3 Planned Objectives

Day 3 will focus on improving the application interface
and preparing the project structure for future features.

Planned objectives:

- Review the existing ResumeAI dashboard.
- Improve the user experience.
- Display validation feedback within the interface.
- Improve navigation.
- Prepare login and registration interfaces.
- Prepare analysis result sections.
- Understand reusable HTML templates.
- Improve responsive design.
- Prepare the application for database integration.
- Maintain existing backend functionality.
- Run regression tests after modifications.
- Update project documentation.
- Commit and push Day 3 development.

The exact implementation scope will be confirmed at
the beginning of Day 3.

---

# 34. Day 2 Developer Reflection

Today I learned how a Python backend communicates
with a website.

I converted the static ResumeAI frontend into a Flask
application and understood how HTTP requests, routes,
templates and form submissions work.

I learned how to receive user input and uploaded file
objects, validate requests and return appropriate
HTTP responses.

I also learned the importance of debugging, application
logging, error handling and automated testing.

I created my first automated Flask test suite containing
20 tests. All 20 tests passed successfully.

I initially made mistakes in web framework concepts,
dynamic routing, logging levels and file validation.

After revision and targeted understanding checks,
I corrected these misunderstandings and scored 30/30
in the final examination.

My next objective is to improve the application interface
and prepare for database, authentication and AI
integration.

---

# 35. Day 2 Final Summary

Learning Topics Completed: 13/15

Final Examination: 30/30

Final Examination Percentage: 100%

Overall Day 2 Academic Score: 78/86

Overall Day 2 Percentage: 90.70%

Combined Day 1 and Day 2 Score: 147/161

Combined Academic Percentage: 91.30%

Manual Practical Checks: 15/15

Automated Backend Tests: 20/20

Automated Test Execution Time: 0.131 seconds

Recorded Project-Specific Cost: Rs. 0

Flask Backend: Implemented

Frontend Integration: Implemented

Backend Validation: Implemented

Application Logging: Implemented

Custom Error Handling: Implemented

Automated Testing: Implemented

Actual Resume Extraction: Pending

Database Integration: Pending

User Authentication: Pending

AI Integration: Pending

Production Deployment: Pending

Reference Tutorial Verification: Pending

Documentation: Prepared

GitHub Backup: Pending

Day 2 Status:
Learning, implementation and automated testing completed.
Final documentation and GitHub backup remain pending.

---

End of Day 2 Development Record.

Date: 27 December 2026

Project: AI-Powered Resume Analyzer and Career Guidance

Developer: Sai Karthikeya Kataram

---## Day 2 - Final Completion Record

Date: 27 December 2026
Status: COMPLETED

- Learning Topics: 15/15
- Final Examination: 30/30
- Academic Score: 78/86 (90.70%)
- Automated Tests: 20/20 Passed
- Manual Checks: 15/15 Passed
- Dependency Check: Passed
- Documentation: Completed
- GitHub Backup: Successful
- Documentation Commit: f01cb69
- Implementation Commit: 90f092f
- Implementation Working Tree: Clean

Day 2 is officially completed.

Next: Day 3 - Professional UI and Flask Integration.


---

# DAY 3 — Advanced Frontend Development, Jinja2 and Integration Testing

## 1. Day 3 Overview

- Date: 29 December 2026
- Start Time: 8:35 AM IST
- Developer: Sai Karthikeya Kataram
- Project Name: AI-Powered Resume Analyzer and Career Guidance
- Application Name: ResumeAI
- Development Environment: Visual Studio Code
- Programming Language: Python 3.13
- Backend Framework: Flask
- Template Engine: Jinja2
- Frontend Technologies: HTML, CSS and JavaScript
- Version Control: Git and GitHub
- Status: Development and testing completed; documentation and GitHub backup pending

### GitHub Repository

https://github.com/SaiKarthikeya-Kataram/AI-Resume-Analyzer

---

## 2. Day 3 Objectives

The main objective of Day 3 was to transform the existing Flask-based resume analyzer prototype into a professional, dynamic, responsive and reusable web application.

Objectives:

- Understand Jinja2 template engine.
- Learn variables, expressions and filters.
- Implement conditional statements and loops.
- Understand template inheritance.
- Create reusable HTML components.
- Improve dashboard design.
- Implement working page navigation.
- Display backend validation errors in the frontend.
- Preserve form data after validation errors.
- Design login and registration pages.
- Create a structured resume analysis results page.
- Understand JavaScript fundamentals.
- Implement responsive mobile navigation.
- Perform frontend and backend integration testing.
- Document development progress.
- Commit and push project changes to GitHub.

---

## 3. Day 3 Topic Completion Tracker

| No. | Topic | Status |
|---|---|---|
| 1 | Introduction to Jinja2 | Completed |
| 2 | Jinja2 Variables and Expressions | Completed |
| 3 | Jinja2 Conditions and Loops | Completed |
| 4 | Template Inheritance | Completed |
| 5 | Reusable HTML Components | Completed |
| 6 | Professional Dashboard Improvements | Completed |
| 7 | Navigation and Page Routing | Completed |
| 8 | Displaying Backend Validation Errors | Completed |
| 9 | Login and Registration Page Design | Completed |
| 10 | Resume Analysis Results Page | Completed |
| 11 | Responsive Design Improvements | Completed |
| 12 | Frontend and Backend Integration Testing | Completed |
| 13 | Final Revision and Assessment | Revision completed; final examination skipped |
| 14 | Update PROJECT_LOG.md | Documentation prepared |
| 15 | Commit and Push to GitHub | Pending |

---

# TOPIC 1 — INTRODUCTION TO JINJA2

## 4. Introduction to Jinja2

Jinja2 is a Python template engine used to generate dynamic HTML pages.

It allows Flask applications to pass backend data into frontend HTML templates.

### Technologies involved

- Python
- Flask
- Jinja2
- HTML
- CSS

### Application Flow

User Request
    |
    v
Flask Route
    |
    v
Python Data
    |
    v
Jinja2 Template
    |
    v
Generated HTML
    |
    v
Web Browser

### Static HTML

Static HTML displays fixed content.

Example:

```html
<h1>Welcome to ResumeAI</h1>
```

### Dynamic HTML

Dynamic HTML can display values received from the backend.

Example:

```python
@app.route("/")
def home():
    return render_template(
        "index.html",
        name="Karthikeya"
    )
```

```html
<h1>Welcome, {{ name }}</h1>
```

### Jinja2 Syntax

| Syntax | Purpose |
|---|---|
| {{ variable }} | Display variables and expressions |
| {% statement %} | Execute template statements |
| {# comment #} | Write template comments |

### Important Learning

Jinja2 executes on the server.

The browser receives the generated HTML rather than the original Jinja2 template instructions.

### Practical Implementation

- Passed Python variables into HTML.
- Displayed dynamic names and sample values.
- Understood communication between Flask and Jinja2.
- Verified dynamic template rendering.

### Assessment

- Questions: 7
- Correct Answers: 7
- Score: 7/7
- Percentage: 100%

Status: Completed

---

# TOPIC 2 — JINJA2 VARIABLES AND EXPRESSIONS

## 5. Variables and Expressions

Learned how to pass different Python data types into HTML templates.

### Supported Data Types

- Strings
- Integers
- Floating-point numbers
- Boolean values
- Lists
- Dictionaries

### Dictionary Example

```python
dashboard = {
    "app_name": "ResumeAI",
    "page_title": "Analyze your resume",
    "description": "Discover your strengths.",
    "status": "Awaiting analysis"
}
```

### Passing Data to HTML

```python
return render_template(
    "index.html",
    dashboard=dashboard
)
```

### Accessing Dictionary Values

```html
<h1>{{ dashboard.page_title }}</h1>

<p>{{ dashboard.description }}</p>
```

### Jinja2 Expressions

```html
{{ 10 + 20 }}

{{ 100 / 2 }}

{{ 10 > 5 }}
```

### Jinja2 Filters

| Filter | Purpose |
|---|---|
| upper | Converts text to uppercase |
| lower | Converts text to lowercase |
| capitalize | Capitalizes the first character |
| title | Capitalizes words |
| length | Returns number of items or characters |
| round | Rounds numeric values |
| default | Provides a fallback for undefined values |

Example:

```html
{{ "python" | upper }}
```

Output:

PYTHON

### List Indexing

```python
skills = ["Python", "Git", "Flask"]
```

| Index | Value |
|---|---|
| 0 | Python |
| 1 | Git |
| 2 | Flask |

List length: 3

### Practical Implementation

Replaced hardcoded dashboard content with dynamic Python values.

Dynamic elements included:

- Application name
- Page title
- Page description
- Analysis status

### Problem Encountered

Changing the page title in app.py did not initially update the browser.

### Reason

The HTML template still contained hardcoded text instead of Jinja2 variables.

### Solution

Replaced hardcoded HTML with:

```html
{{ dashboard.page_title }}
```

### Result

The dashboard successfully displayed backend-controlled values.

### Assessment

- Questions: 10
- Correct Answers: 8
- Score: 8/10
- Percentage: 80%

### Retest Record

Initial targeted retest:

- Score: 0/2

Final understanding check:

- Score: 3/3

### Concepts Corrected

- List indexing starts from zero.
- List length represents the total number of elements.
- The length of a list is not the combined length of its strings.

Status: Completed

---

# TOPIC 3 — JINJA2 CONDITIONS AND LOOPS

## 6. Conditional Statements

Learned how to display different frontend content depending on backend values.

### If Statement

```html
{% if dashboard.analyzed %}
    <p>Analysis completed</p>
{% else %}
    <p>Awaiting analysis</p>
{% endif %}
```

### If-Elif-Else

```html
{% if score >= 80 %}
    <p>Excellent</p>
{% elif score >= 60 %}
    <p>Good</p>
{% else %}
    <p>Needs improvement</p>
{% endif %}
```

The score thresholds above were learning examples, not validated resume assessment criteria.

### For Loops

```html
{% for skill in skills %}
    <p>{{ skill }}</p>
{% endfor %}
```

### Loop Variables

| Variable | Purpose |
|---|---|
| loop.index | Iteration number starting from 1 |
| loop.index0 | Iteration number starting from 0 |
| loop.first | Identifies the first iteration |
| loop.last | Identifies the last iteration |
| loop.length | Returns total number of items |

### Empty List Handling

```html
{% for insight in insights %}
    <p>{{ insight.title }}</p>
{% else %}
    <p>No insights available yet.</p>
{% endfor %}
```

### Practical Implementation

Added conditional dashboard states:

- Awaiting analysis
- Analysis completed
- Sample match score
- Dynamic insight cards
- Empty insights state

### Problem Encountered

Python SyntaxError involving mismatched closing brackets.

Error:

```text
SyntaxError: closing parenthesis ']' does not match opening parenthesis '{'
```

### Solution

Replaced the affected dictionary with a correctly structured Python dictionary.

Verified matching:

- Curly braces
- Square brackets
- Parentheses
- Commas

### Result

Successfully tested:

- Sample score of 85%.
- Analysis completed status.
- Dynamic insights.
- Empty insights message.

Restored the default dashboard state after testing.

### Assessment

- Score: 10/10
- Percentage: 100%

Status: Completed

---

# TOPIC 4 — TEMPLATE INHERITANCE

## 7. Template Inheritance

Template inheritance allows multiple HTML pages to reuse a common parent layout.

### DRY Principle

DRY stands for Don't Repeat Yourself.

Benefits:

- Reduces duplicated code.
- Improves maintainability.
- Maintains consistent page layouts.
- Simplifies future design changes.

### Parent Template

File:

templates/base.html

Example:

```html
<!DOCTYPE html>
<html>
<head>
    <title>
        {% block title %}
        ResumeAI
        {% endblock %}
    </title>
</head>
<body>

    {% block content %}
    {% endblock %}

</body>
</html>
```

### Child Template

File:

templates/index.html

Example:

```html
{% extends "base.html" %}

{% block content %}

<h1>ResumeAI Dashboard</h1>

{% endblock %}
```

### Important Jinja2 Keywords

- extends
- block
- endblock
- super

### Practical Implementation

Created a shared base template containing:

- HTML document structure
- Metadata
- CSS stylesheet reference
- Sidebar layout
- Main content area
- Footer

Updated index.html to inherit the base template.

### Testing

- Dashboard loaded successfully.
- Existing design remained functional.
- Form submission remained functional.
- All 20 existing automated tests were reported as passing.

### Assessment

- Score: 10/10
- Percentage: 100%

Status: Completed

---

# TOPIC 5 — REUSABLE HTML COMPONENTS

## 8. Reusable Components

Reusable components allow common HTML structures to be maintained in separate files.

### Component Directory

```text
templates/
    components/
        sidebar.html
        macros.html
```

### Include Statement

```html
{% include "components/sidebar.html" %}
```

### Macros

Macros are reusable template functions.

Example:

```html
{% macro skill_card(skill) %}

<div class="skill-card">
    {{ skill }}
</div>

{% endmacro %}
```

### Importing Macros

```html
{% from "components/macros.html" import skill_card %}
```

### Calling Macros

```html
{{ skill_card("Python") }}
```

### Difference Between Template Features

| Feature | Purpose |
|---|---|
| extends | Inherits a parent template |
| include | Inserts another template |
| macro | Defines reusable template content |
| import | Imports template macros |

### Practical Implementation

Created reusable components for:

- Sidebar navigation
- Insight cards

Later expanded macros to support:

- SVG icons
- Statistics cards
- Insight cards

### Problem Encountered

Jinja2 UndefinedError.

```text
The template 'components/macros.html'
does not export the requested name 'insight_card'
```

### Explanation

Jinja2 found the template but could not import the requested macro.

The exact original cause was not independently established.

Possible causes included:

- Unsaved template.
- Incorrect macro name.
- Missing macro definition.
- Incorrect macro placement.

### Solution

Replaced macros.html with a correctly defined top-level macro.

Saved the file and restarted Flask.

### Result

- Dashboard rendered successfully.
- Reusable insight cards displayed correctly.
- Sidebar component worked correctly.
- Existing automated tests were reported as passing.

### Assessment

- Score: 10/10
- Percentage: 100%

Status: Completed

---

# TOPIC 6 — PROFESSIONAL DASHBOARD IMPROVEMENTS

## 9. UI and UX Fundamentals

### UI

User Interface refers to the visual appearance and interactive controls of an application.

### UX

User Experience refers to how users interact with and experience an application.

### Design Principles Learned

- Visual hierarchy
- Consistency
- Whitespace
- Typography
- Color contrast
- Accessibility
- Responsiveness
- User feedback

### Selected Design Style

Professional SaaS dashboard with a light theme.

### Application Branding

- Application Name: ResumeAI
- Tagline: Career Intelligence
- Primary Color: Blue
- Background: Light slate
- Cards: White
- Navigation: Sidebar-based layout

### CSS Design System

```css
:root {
    --primary: #2563eb;
    --primary-dark: #1d4ed8;
    --primary-light: #eff6ff;
    --background: #f1f5f9;
    --surface: #ffffff;
    --text-primary: #0f172a;
    --text-secondary: #64748b;
    --border: #e2e8f0;
}
```

### Dashboard Improvements

- Professional sidebar navigation.
- SVG icons.
- Application branding.
- Dashboard statistics cards.
- Improved resume upload section.
- Target job role input.
- Resume text input.
- Privacy information.
- Consent checkbox.
- Improved analysis button.
- Resume match score preview.
- Insight cards.
- Footer.
- Responsive layout.

### Dashboard Statistics

- Total Analyses
- Latest Match
- Skills Identified

These statistics currently contain default preview values rather than database-backed information.

### Reusable Macros

Implemented:

- icon()
- stat_card()
- insight_card()

### Accessibility Improvements

- Form labels.
- Keyboard focus indicators.
- Semantic HTML.
- Navigation labels.
- Decorative SVG icons marked appropriately.
- Reduced-motion support.

### Practical Verification

The redesigned dashboard was visually verified through a browser screenshot.

All 13 practical checklist items were reported as completed.

### Assessment

- Score: 10/10
- Percentage: 100%

Status: Completed

---

# TOPIC 7 — NAVIGATION AND PAGE ROUTING

## 10. Flask Navigation

Learned how Flask routes connect URLs to Python view functions.

Example:

```python
@app.route("/overview")
def overview():
    return render_template("overview.html")
```

### Dynamic URL Generation

```html
<a href="{{ url_for('overview') }}">
    Overview
</a>
```

### Benefits of url_for()

- Avoids hardcoded URLs.
- Generates URLs from Flask endpoint names.
- Simplifies route maintenance.
- Improves application organization.

### Workspace Navigation Routes

| Page | URL | Endpoint |
|---|---|---|
| Overview | /overview | overview |
| Analyze Resume | / | home |
| Skill Gaps | /skill-gaps | skill_gaps |
| Career Roadmap | /career-roadmap | career_roadmap |
| Interview Prep | /interview-prep | interview_prep |
| Analysis History | /history | history |
| Settings | /settings | settings |

### Active Navigation

Used request.endpoint to identify the current page.

The Analyze Resume navigation link is also highlighted when the analyze endpoint is active.

### Templates Created

- overview.html
- feature_page.html

### Reusable Feature Page

The feature page accepts dynamic:

- Page title
- Description

This allows multiple placeholder pages to reuse one HTML template.

### Problem Encountered

The dashboard displayed duplicate navigation and incorrect sidebar positioning.

### Solution

Replaced the complete sidebar component with a correctly structured template.

### Result

- Navigation links worked correctly.
- Active page highlighting worked.
- Shared layouts remained consistent.
- Placeholder feature pages displayed correctly.

The exact original markup error was not independently established.

### Assessment

- Score: 10/10
- Percentage: 100%

Status: Completed

---

# TOPIC 8 — DISPLAYING BACKEND VALIDATION ERRORS

## 11. Frontend and Backend Validation

### Frontend Validation

Validation performed in the browser.

Examples:

- Required fields.
- File selection restrictions.
- HTML input types.

### Backend Validation

Validation performed by the Flask server.

Backend validation is necessary because browser restrictions can be bypassed.

### Validation Rules Implemented

1. Target job role is required.
2. User consent is required.
3. Resume text or a resume file is required.
4. Only one resume input method is allowed.
5. Uploaded filenames must end with PDF or DOCX extensions.
6. Total request size must not exceed 5 MiB.

The interface describes the request limit as 5 MB.

### Important Limitation

Checking a file extension does not establish that a file contains a valid PDF or DOCX document.

Actual document parsing and content validation are planned for Day 5.

### Validation Error Helper

```python
def validation_error(
    message,
    role,
    resume_text,
    consent
):
    return render_template(
        "index.html",
        dashboard=get_dashboard(),
        error=message,
        role=role,
        resume_text=resume_text,
        consent=consent
    ), 400
```

### Displaying Errors in Jinja2

```html
{% if error %}

<div class="error-message" role="alert">
    <h3>Unable to submit resume</h3>
    <p>{{ error }}</p>
</div>

{% endif %}
```

### Form Data Preservation

Preserved:

- Target job role.
- Pasted resume text.
- Consent checkbox state.

Example:

```html
<input
    type="text"
    name="role"
    value="{{ role | default('') }}"
>
```

### Uploaded File Limitation

Browsers do not allow a server to automatically restore a previously selected local file.

Users must select the file again after a validation error.

### Oversized Request Limitation

When Flask rejects an oversized request, submitted form values may not be available for preservation.

### Error Styling

Implemented:

- Red error container.
- Error icon.
- Clear error heading.
- Backend error message.
- File reselection instructions.
- Accessible alert role.

### Result

Backend validation errors are displayed inside the dashboard instead of an unstyled response page.

All 11 practical checklist items were reported as completed.

### Assessment

- Score: 10/10
- Percentage: 100%

Status: Completed

---

# TOPIC 9 — LOGIN AND REGISTRATION PAGE DESIGN

## 12. Authentication Fundamentals

### Registration

The process of creating a new user account.

### Authentication

The process of verifying a user's identity.

### Authorization

The process of determining which resources and actions a user is permitted to access.

### Password Masking

Hides password characters visually.

Password masking does not encrypt or securely store passwords.

### Password Hashing

Transforms a password into a one-way representation used for secure password verification.

Actual password hashing will be implemented during authentication development.

### Templates Created

```text
templates/
    auth_base.html
    login.html
    register.html
```

### Authentication Routes

```python
@app.route("/login")
def login():
    return render_template("login.html")
```

```python
@app.route("/register")
def register():
    return render_template("register.html")
```

### Login Page Features

- Email input.
- Password input.
- Sign-in button.
- Registration link.
- Back to Dashboard link.
- Preview mode notice.
- Responsive design.

### Registration Page Features

- Full name input.
- Email input.
- Password input.
- Confirm password input.
- Create Account button.
- Login link.
- Back to Dashboard link.
- Preview mode notice.

### Current Authentication Status

Authentication is not enabled.

The forms are interface previews only.

Submission buttons are disabled.

No user accounts are created.

No passwords are stored.

No database is connected.

### Security Note

Use dummy information only in the current authentication previews.

The preview forms are not production-ready. Real authentication must use appropriate POST handling, password hashing, session protection, CSRF protection and backend validation.

### Problem Encountered

Authentication pages initially appeared without their intended styling.

### Troubleshooting Performed

- Checked authentication CSS classes.
- Saved the stylesheet.
- Restarted Flask.
- Refreshed the browser.

The exact original cause was not independently confirmed.

### Result

Corrected styling and functionality were reported as working.

All 11 practical checklist items were reported as completed.

### Assessment

- Score: 10/10
- Percentage: 100%

Status: Completed — UI only

---

# TOPIC 10 — RESUME ANALYSIS RESULTS PAGE

## 13. Structured Results Data

Created a Python function that generates demonstration results.

Function:

```python
get_sample_results(role, resume_text, filename)
```

### Data Structure

The results dictionary contains:

- role
- score
- resume_characters
- filename
- is_demo
- skills
- missing_skills
- suggestions
- roadmap
- projects
- interview_questions

### Example

```python
results = {
    "role": "AI Engineer",
    "score": 85,
    "skills": [
        "Python",
        "Git",
        "Flask"
    ],
    "missing_skills": [
        "Machine Learning",
        "SQL"
    ]
}
```

### Passing Results to HTML

```python
return render_template(
    "results.html",
    results=results
)
```

### Results Template Created

templates/results.html

### Results Page Sections

1. Resume Analysis Results
2. Resume Match Score
3. Identified Skills
4. Missing Skills
5. Resume Improvement Suggestions
6. Career Roadmap
7. Recommended Projects
8. Interview Preparation
9. Submission Details

### Sample Match Score

85%

This score is hardcoded demonstration data.

It is not calculated from the submitted resume.

### Sample Identified Skills

- Python
- Git
- GitHub
- Flask
- HTML
- CSS

### Sample Missing Skills

- Machine Learning
- SQL
- PyTorch
- LLMs

These skills are examples, not actual extracted skills or personalized skill gaps.

### Sample Resume Suggestions

- Add measurable achievements where supported by experience.
- Highlight relevant technical skills.
- Improve project descriptions.
- Include relevant GitHub repository links.
- Use clear and consistent formatting.

### Sample Career Roadmap

| Phase | Duration |
|---|---|
| Python and SQL | Weeks 1–2 |
| Machine Learning | Weeks 3–5 |
| Deep Learning | Weeks 6–8 |
| LLMs and AI Applications | Weeks 9–12 |

### Sample Recommended Projects

| Project | Difficulty |
|---|---|
| AI Text Detector | Intermediate |
| Customer Churn Prediction | Beginner |
| Document Question Answering | Advanced |

### Sample Interview Questions

1. What is supervised learning?
2. Explain overfitting and underfitting.
3. What is the difference between training and testing data?
4. How does a transformer model work?
5. Explain one of your projects and the challenges you faced.

### Submission Details

Displayed actual received metadata:

- Target job role.
- Uploaded filename, if applicable.
- Number of pasted resume characters.
- AI analysis status.

### Demo Transparency

Added a prominent demonstration notice explaining:

- Results are illustrative.
- The resume has not been analyzed by AI.
- Scores and recommendations are not actual findings.

### Navigation Buttons

- Analyze Another Resume
- Back to Overview

### Problem 1

Results page initially appeared without the intended CSS styling.

### Troubleshooting

- Checked results template.
- Checked stylesheet.
- Saved project files.
- Restarted Flask.
- Refreshed the browser.

### Result

Styled results page was visually verified.

The exact original styling problem was not independently established.

### Problem 2

VS Code displayed three CSS diagnostics caused by Jinja2 expressions inside an inline CSS declaration.

Original approach:

```html
<div style="width: {{ results.score }}%;">
</div>
```

### Solution

Replaced the inline progress bar with a native HTML progress element.

```html
<progress
    class="result-progress"
    value="{{ results.score }}"
    max="100">
</progress>
```

Added browser-compatible progress styling in style.css.

### Result

- Progress bar rendered successfully.
- VS Code diagnostics were reported as resolved.
- Results page displayed the sample score.
- Existing tests were updated to verify results page content.

### Future Accessibility Improvement

Add an accessible name to the progress element.

Example:

```html
aria-label="Sample resume match score"
```

### Practical Verification

All 13 practical checklist items were reported as completed.

All 20 automated tests were reported as passing.

### Assessment

- Score: 10/10
- Percentage: 100%

Status: Completed — demonstration results only

---

# TOPIC 11 — RESPONSIVE DESIGN AND JAVASCRIPT

## 14. Responsive Web Design

Responsive web design allows an application to adapt to different screen sizes.

### Screen Widths Discussed

- Desktop: 1440px
- Laptop: 1024px
- Tablet: 768px
- Mobile: 390px
- Small mobile: 320px

### CSS Media Queries

```css
@media (max-width: 768px) {

    .dashboard-grid {
        grid-template-columns: 1fr;
    }

}
```

### Responsive Improvements

- Collapsible mobile sidebar.
- Single-column mobile dashboard.
- Responsive statistics cards.
- Responsive results cards.
- Responsive authentication pages.
- Improved spacing.
- Larger touch targets.
- Horizontal overflow prevention.
- Responsive form elements.
- Flexible navigation.

### JavaScript Fundamentals

JavaScript adds interactive behavior to web pages.

### Concepts Learned

| Concept | Purpose |
|---|---|
| const | Declares a binding that cannot be reassigned |
| getElementById() | Finds an HTML element |
| addEventListener() | Listens for events |
| classList.toggle() | Adds or removes CSS classes |
| classList.add() | Adds a CSS class |
| classList.remove() | Removes a CSS class |
| setAttribute() | Updates an HTML attribute |
| function | Defines reusable behavior |

### JavaScript File Created

static/js/navigation.js

### Mobile Navigation Implementation

```javascript
const menuButton =
    document.getElementById("mobile-menu-toggle");

const mobileNavigation =
    document.getElementById("mobile-navigation");

if (menuButton && mobileNavigation) {

    document.documentElement.classList.add(
        "js-enabled"
    );

    menuButton.addEventListener("click", function () {

        const isOpen =
            mobileNavigation.classList.toggle("open");

        menuButton.classList.toggle("active", isOpen);

        menuButton.setAttribute(
            "aria-expanded",
            String(isOpen)
        );

    });

    document.addEventListener("keydown", function (event) {

        if (
            event.key === "Escape" &&
            mobileNavigation.classList.contains("open")
        ) {

            mobileNavigation.classList.remove("open");

            menuButton.classList.remove("active");

            menuButton.setAttribute(
                "aria-expanded",
                "false"
            );

            menuButton.focus();

        }

    });

}
```

### JavaScript Features Implemented

- Hamburger menu.
- Open and close mobile navigation.
- Animated hamburger icon.
- Escape key support.
- Dynamic aria-expanded attribute.
- Focus restoration.
- Navigation fallback when JavaScript is unavailable.

### Accessibility Attributes

- aria-label
- aria-expanded
- aria-controls
- aria-current

### Mobile Testing

Used Chrome Developer Tools and device emulation.

Keyboard shortcuts:

```text
F12

Ctrl + Shift + M
```

### Practical Verification

The developer reported successful checks for:

- Desktop dashboard.
- Mobile navigation.
- Opening and closing the menu.
- Escape key behavior.
- Mobile page navigation.
- Login page responsiveness.
- Registration page responsiveness.
- Results page responsiveness.
- No horizontal overflow at 320px.
- No unexpected browser console errors.

All 14 practical checklist items were reported as completed.

### Additional Automated Tests

Added four tests:

1. test_mobile_menu_button
2. test_mobile_navigation
3. test_navigation_javascript
4. test_mobile_menu_accessibility

### Automated Test Count

Previous tests: 20

New tests: 4

Total tests: 24

All 24 tests were reported as passing.

### Testing Limitation

Flask's test client verifies HTML responses and JavaScript file delivery.

It does not execute JavaScript or verify actual browser rendering.

Mobile behavior was checked manually.

### Assessment

- Score: 10/10
- Percentage: 100%

Status: Completed

---

# TOPIC 12 — FRONTEND AND BACKEND INTEGRATION TESTING

## 15. Software Testing Fundamentals

Integration testing verifies that different application components communicate and work together correctly.

### Testing Types

| Testing Type | Purpose |
|---|---|
| Unit Testing | Tests individual functions |
| Integration Testing | Tests connected components |
| System Testing | Tests the complete system |
| End-to-End Testing | Tests complete user journeys |
| Regression Testing | Detects failures in previously working features |

### Positive Testing

Tests valid inputs and expected successful behavior.

Example:

- Valid target job role.
- Valid pasted resume text.
- Consent provided.
- Expected response: HTTP 200.

### Negative Testing

Tests invalid inputs and expected error handling.

Example:

- Missing target job role.
- Expected response: HTTP 400.

### Regression Testing

Ensures new features do not break previously working functionality.

### HTTP Status Codes

| Code | Meaning |
|---|---|
| 200 | OK |
| 400 | Bad Request |
| 404 | Not Found |
| 405 | Method Not Allowed |
| 413 | Content Too Large |
| 500 | Internal Server Error |

### Testing Framework

Python unittest.

### Flask Test Client

Allows simulated HTTP requests without manually opening a browser.

Example:

```python
def test_homepage(self):

    response = self.client.get("/")

    self.assertEqual(
        response.status_code,
        200
    )
```

### Assertions Learned

- assertEqual()
- assertIn()
- assertNotIn()
- subTest()

### Test File Updated

tests/test_app.py

### New Integration Tests

Added 16 tests:

1. test_overview_page
2. test_skill_gaps_page
3. test_career_roadmap_page
4. test_interview_prep_page
5. test_settings_page
6. test_registration_page
7. test_login_page_content
8. test_shared_template
9. test_css_file
10. test_validation_error_display
11. test_preserve_target_role
12. test_preserve_resume_text
13. test_complete_results_page
14. test_demo_results_notice
15. test_results_html_escaping
16. test_empty_analysis_history

### Example Integration Test

```python
def test_preserve_target_role(self):

    response = self.client.post(
        "/analyze",
        data={
            "role": "AI Engineer",
            "resume_text": "Python and Git"
        }
    )

    self.assertEqual(
        response.status_code,
        400
    )

    self.assertIn(
        b'value="AI Engineer"',
        response.data
    )
```

### HTML Escaping Test

Verified that user-provided script markup is escaped in the results page.

This is a targeted HTML escaping check, not a complete security audit.

### Automated Test Distribution

| Development Stage | Tests |
|---|---|
| Day 2 | 20 |
| Day 3 Topic 11 | 4 |
| Day 3 Topic 12 | 16 |
| Total | 40 |

### Automated Testing Command

```powershell
python -m unittest discover -s tests -v
```

### Reported Result

- Total Tests: 40
- Passed: 40
- Failed: 0
- Success Rate: 100%

The developer confirmed that all tests passed.

The complete final terminal output was not independently inspected.

### Dependency Verification

Command:

```powershell
python -m pip check
```

The developer reported no broken package requirements.

### Manual Integration Testing

Verified the following through the developer's checklist:

- Dashboard loads.
- All seven navigation links work.
- Login and registration previews load.
- Valid resume submission displays demo results.
- All results sections appear.
- Validation errors display correctly.
- Form data is preserved after ordinary validation errors.
- Mobile navigation works.
- Analyze Another Resume button works.
- Back to Overview button works.
- No unexpected browser console errors.
- No unexpected Flask server errors.

All 15 practical checklist items were reported as completed.

### Assessment

- Score: 10/10
- Percentage: 100%

Status: Completed

---

# TOPIC 13 — FINAL REVISION AND ASSESSMENT

## 16. Final Revision

Completed revision of all 12 technical topics.

### Concepts Revised

- Jinja2 template engine.
- Variables and expressions.
- Filters.
- List indexing.
- Conditional statements.
- Loops.
- Template inheritance.
- Reusable components.
- UI and UX fundamentals.
- Flask navigation.
- Backend validation.
- Authentication fundamentals.
- Dynamic results rendering.
- Responsive design.
- JavaScript.
- Integration testing.
- Regression testing.
- HTTP status codes.

### Final Examination

Planned Examination:

- Questions: 30
- Maximum Marks: 30

Status: Skipped at the developer's request due to other commitments and limited time.

No examination score was assigned.

The skipped examination is excluded from assessment totals.

Topic 13 Status: Revision completed; final examination skipped.

---

## 17. Day 3 Assessment Results

| Topic | Score | Percentage |
|---|---|---|
| Introduction to Jinja2 | 7/7 | 100% |
| Variables and Expressions | 8/10 | 80% |
| Conditions and Loops | 10/10 | 100% |
| Template Inheritance | 10/10 | 100% |
| Reusable Components | 10/10 | 100% |
| Dashboard Improvements | 10/10 | 100% |
| Navigation and Routing | 10/10 | 100% |
| Backend Validation | 10/10 | 100% |
| Authentication UI | 10/10 | 100% |
| Results Page | 10/10 | 100% |
| Responsive Design | 10/10 | 100% |
| Integration Testing | 10/10 | 100% |
| Final Examination | Skipped | N/A |
| Total | 115/117 | 98.29% |

### Assessment Summary

- Total Questions Attempted: 117
- Correct Answers: 115
- Incorrect Answers: 2
- Overall Accuracy: 98.29%
- Targeted retests excluded from total.
- Final examination excluded from total.

### Areas Initially Requiring Improvement

- List indexing.
- List length calculation.

Both concepts were subsequently revised and successfully answered during the final targeted understanding check.

---

## 18. Cumulative Learning Performance

| Day | Score | Percentage |
|---|---|---|
| Day 1 | 69/75 | 92.00% |
| Day 2 | 78/86 | 90.70% |
| Day 3 | 115/117 | 98.29% |
| Overall | 262/278 | 94.24% |

### Performance Summary

- Total Assessed Questions: 278
- Total Correct Answers: 262
- Total Incorrect Answers: 16
- Overall Accuracy: 94.24%

Retests are excluded.

The skipped Day 3 final examination is excluded.

---

## 19. Current Project Folder Structure

```text
AI-Resume-Analyzer/
|
|-- .venv/
|
|-- static/
|   |-- css/
|   |   |-- style.css
|   |
|   |-- js/
|       |-- navigation.js
|
|-- templates/
|   |-- components/
|   |   |-- sidebar.html
|   |   |-- macros.html
|   |
|   |-- base.html
|   |-- index.html
|   |-- overview.html
|   |-- feature_page.html
|   |-- auth_base.html
|   |-- login.html
|   |-- register.html
|   |-- results.html
|
|-- tests/
|   |-- test_app.py
|
|-- app.py
|-- requirements.txt
|-- PROJECT_LOG.md
|-- README.md
|-- LICENSE
|-- .gitignore
```

Generated cache directories and other ignored local files are omitted from this structure.

---

## 20. Files Created During Day 3

| File | Purpose |
|---|---|
| templates/base.html | Shared workspace layout |
| templates/components/sidebar.html | Reusable sidebar navigation |
| templates/components/macros.html | Reusable SVG icons and cards |
| templates/overview.html | Workspace overview |
| templates/feature_page.html | Reusable placeholder feature page |
| templates/auth_base.html | Shared authentication layout |
| templates/login.html | Login interface |
| templates/register.html | Registration interface |
| templates/results.html | Demonstration analysis results |
| static/js/navigation.js | Mobile navigation behavior |

Total new application files: 10

---

## 21. Existing Files Modified During Day 3

| File | Changes |
|---|---|
| app.py | Routes, dashboard data, validation and demo results |
| templates/index.html | Dynamic dashboard and validation feedback |
| static/css/style.css | Dashboard, authentication, results and responsive styling |
| tests/test_app.py | Expanded automated testing |
| PROJECT_LOG.md | Day 3 development documentation |

---

## 22. Current Backend Routes

| URL | Method | Purpose |
|---|---|---|
| / | GET | Resume analysis dashboard |
| /overview | GET | Workspace overview |
| /analyze | GET, POST | Resume submission and demo results |
| /skill-gaps | GET | Skill gaps placeholder |
| /career-roadmap | GET | Career roadmap placeholder |
| /interview-prep | GET | Interview preparation placeholder |
| /history | GET | Analysis history placeholder |
| /history/<int:analysis_id> | GET | Learning demonstration for dynamic routes |
| /settings | GET | Settings placeholder |
| /login | GET | Login interface |
| /register | GET | Registration interface |
| /user/<name> | GET | Learning demonstration for dynamic routes |

### Custom Error Handlers

- HTTP 404
- HTTP 405
- HTTP 413
- HTTP 500

The GET version of /analyze currently returns a simple learning response.

Actual analysis history retrieval is not implemented.

---

## 23. Current Application Functions

| Function | Purpose |
|---|---|
| get_dashboard() | Returns dashboard display data |
| get_sample_results() | Generates illustrative analysis results |
| home() | Renders dashboard |
| login() | Renders login interface |
| register() | Renders registration interface |
| validation_error() | Displays validation feedback |
| analyze() | Validates resume submissions and displays demo results |
| user() | Demonstrates dynamic route and escaping |
| view_analysis() | Demonstrates integer route parameters |
| overview() | Renders workspace overview |
| skill_gaps() | Renders skill gaps placeholder |
| career_roadmap() | Renders roadmap placeholder |
| interview_prep() | Renders interview placeholder |
| history() | Renders empty history placeholder |
| settings() | Renders settings placeholder |
| page_not_found() | Handles HTTP 404 |
| method_not_allowed() | Handles HTTP 405 |
| request_too_large() | Handles HTTP 413 |
| internal_server_error() | Handles HTTP 500 |

---

## 24. Current Application Architecture

```text
USER
  |
  v
WEB BROWSER
  |
  | HTML, CSS, JavaScript
  v
FLASK APPLICATION
  |
  | Routing and request handling
  v
BACKEND VALIDATION
  |
  | Validated submission
  v
SAMPLE RESULTS GENERATOR
  |
  | Python dictionary
  v
JINJA2 TEMPLATE ENGINE
  |
  | Generated HTML
  v
RESULTS PAGE
```

### Current Architecture Limitations

The following components are not connected yet:

- Database.
- Authentication system.
- Resume document parser.
- LLM API.
- Persistent analysis history.

---

## 25. Current Resume Submission Workflow

1. User opens the dashboard.
2. User enters a target job role.
3. User uploads a PDF or DOCX file, or pastes resume text.
4. User provides consent.
5. Browser sends a POST request to /analyze.
6. Flask receives the form data.
7. Backend validation checks the submission.
8. Invalid submissions return validation feedback.
9. Valid submissions generate sample results.
10. Flask passes the results dictionary to Jinja2.
11. Jinja2 renders the results page.
12. User views the illustrative score and recommendations.

No external AI service is called during this workflow.

Uploaded documents are not parsed for text yet.

---

## 26. Dependencies and Environment

No new Python packages were installed during Day 3.

Jinja2 was already installed as a Flask dependency during Day 2.

### Existing Dependencies

```text
blinker==1.9.0
click==8.5.1
Flask==3.1.3
itsdangerous==2.2.0
Jinja2==3.1.6
MarkupSafe==3.0.4
Werkzeug==3.1.9
```

These versions were recorded during Day 2.

### Python Environment

- Python 3.13.17
- Virtual environment: .venv
- Operating system: Windows
- Editor: Visual Studio Code
- Shell: PowerShell

### JavaScript Dependencies

None.

The mobile navigation uses plain JavaScript.

### Testing Dependencies

No additional packages.

Python's built-in unittest framework is used.

---

## 27. Important Commands Used

### Activate Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Temporary PowerShell Policy Adjustment

Use only if virtual environment activation is blocked.

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

### Start Flask

```powershell
python app.py
```

### Stop Flask

```text
Ctrl + C
```

### Run Automated Tests

```powershell
python -m unittest discover -s tests -v
```

### Verify Dependencies

```powershell
python -m pip check
```

### Check Git Status

```powershell
git status
```

### Check Recent Commits

```powershell
git log --oneline -5
```

### Hard Refresh Browser

```text
Ctrl + Shift + R
```

### Open Browser Developer Tools

```text
F12
```

### Toggle Device Emulation

```text
Ctrl + Shift + M
```

---

## 28. Errors Encountered and Solutions

| Problem | Solution | Status |
|---|---|---|
| Dynamic page title did not update | Replaced hardcoded HTML with Jinja2 variables | Resolved |
| Python mismatched bracket SyntaxError | Corrected dictionary and list structure | Resolved |
| Jinja2 macro import UndefinedError | Replaced macro with valid top-level definition | Resolved |
| Duplicate sidebar and incorrect layout | Replaced complete sidebar template | Resolved |
| Authentication pages appeared unstyled | Checked CSS, saved files and refreshed browser | Reported resolved |
| Results page appeared unstyled | Checked stylesheet and refreshed application | Resolved |
| Three CSS editor diagnostics | Replaced inline Jinja2 CSS with native progress element | Reported resolved |

### Debugging Lessons

- Read error messages carefully.
- Identify the affected file and line number.
- Check template variable names.
- Check matching brackets.
- Verify files are saved.
- Verify imported macros exist.
- Inspect HTML nesting.
- Verify stylesheet paths.
- Restart Flask when necessary.
- Refresh browser resources.
- Run regression tests after fixes.

Some exact root causes were not independently established.

---

## 29. Security and Privacy Progress

### Implemented

- Backend form validation.
- Consent requirement.
- Filename extension restrictions.
- Total request size limit.
- Jinja2 HTML autoescaping.
- Explicit escaping for dynamic route input.
- Targeted HTML escaping test.
- Generic internal server error response.
- Privacy information on dashboard.
- Demo results transparency.
- Disabled authentication submission buttons.
- Existing Git ignore rules for private files and secrets.

### Not Yet Implemented

- Secure user authentication.
- Password hashing.
- Secure session management.
- CSRF protection.
- Database access control.
- Actual file content validation.
- Malware scanning.
- Rate limiting.
- Production deployment security.
- Secure API key integration.
- Data retention and deletion controls.
- Complete security audit.

### Security Rules

- Never commit API keys to GitHub.
- Never commit real user resumes.
- Never commit passwords.
- Never expose Flask debugger PINs.
- Never use Flask debug mode in production.
- Never present demonstration results as real AI analysis.
- Never invent qualifications or experience for users.
- Use dummy credentials until secure authentication is implemented.

---

## 30. Current Feature Status

| Feature | Status |
|---|---|
| Professional dashboard | Completed |
| Flask application | Completed for current scope |
| Jinja2 dynamic templates | Completed |
| Template inheritance | Completed |
| Reusable HTML components | Completed |
| Workspace navigation | Completed |
| Resume upload interface | Completed |
| Resume text input | Completed |
| Target role input | Completed |
| Backend validation | Completed for current scope |
| Validation error display | Completed |
| Form data preservation | Completed for ordinary errors |
| Consent checkbox | Completed |
| Login interface | Completed |
| Registration interface | Completed |
| Demo analysis results | Completed |
| Demo match score | Completed |
| Demo skill gaps | Completed |
| Demo career roadmap | Completed |
| Demo project recommendations | Completed |
| Demo interview questions | Completed |
| Responsive design | Completed for tested layouts |
| Mobile navigation | Completed |
| Automated integration tests | 40 reported passing |
| Database integration | Pending |
| Real user registration | Pending |
| Real user authentication | Pending |
| Password hashing | Pending |
| User logout | Pending |
| PDF text extraction | Pending |
| DOCX text extraction | Pending |
| AI API integration | Pending |
| Real skill extraction | Pending |
| Real resume analysis | Pending |
| Persistent analysis history | Pending |
| Production deployment | Pending |

---

## 31. Known Limitations and Technical Debt

1. Resume match score is hardcoded demonstration data.

2. Identified skills and missing skills are sample values.

3. Career roadmap and project recommendations are not personalized.

4. Uploaded files are checked by filename extension only.

5. Actual PDF and DOCX text extraction is not implemented.

6. Login and registration are interface previews.

7. No user database exists.

8. No authentication sessions exist.

9. No persistent analysis history exists.

10. The results page is returned directly after a POST request. Refreshing the page may trigger a browser resubmission prompt.

11. Dashboard statistics are not connected to persistent data.

12. The native progress element should receive an accessible name.

13. The custom HTTP 405 handler should preserve the Allow response header.

14. Authentication preview forms must be replaced with secure POST-based forms before enabling submission.

15. The Flask test client does not execute browser JavaScript.

16. Existing automated tests do not constitute complete security or accessibility testing.

17. Flask debug mode is enabled for local development only.

18. Full production error handling and deployment configuration remain pending.

19. Mobile navigation behavior during viewport resizing requires further edge-case testing.

20. The tutorial reference has not been independently reviewed and is not being claimed as the basis of the completed implementation.

---

## 32. Interview Preparation

### Question 1: What is Jinja2?

Jinja2 is a Python template engine used to generate dynamic HTML pages using data passed from a backend application.

### Question 2: Why did you use Jinja2?

I used Jinja2 to connect Flask backend data with frontend HTML, render dynamic content and create reusable templates.

### Question 3: What is template inheritance?

Template inheritance allows multiple HTML pages to reuse a common parent template, reducing duplicate code and maintaining a consistent layout.

### Question 4: What is the DRY principle?

DRY stands for Don't Repeat Yourself. It encourages reusable code instead of repeating the same implementation in multiple places.

### Question 5: What is the difference between include and extends?

Include inserts another template into the current page, while extends allows a child template to inherit a parent template.

### Question 6: What is a Jinja2 macro?

A macro is a reusable template function that generates HTML content using parameters.

### Question 7: What is url_for()?

url_for() is a Flask function that generates URLs using endpoint names.

### Question 8: Why is backend validation important?

Frontend validation can be bypassed. Backend validation ensures incoming data satisfies application requirements before processing.

### Question 9: How do you preserve form data?

I pass previously submitted values back to the Jinja2 template when a validation error occurs.

### Question 10: What is responsive design?

Responsive design allows a website to adapt to different screen sizes using flexible layouts and CSS media queries.

### Question 11: Why did you use JavaScript?

I used JavaScript to implement interactive mobile navigation, handle click and keyboard events, and update accessibility attributes.

### Question 12: What is integration testing?

Integration testing verifies that different application components communicate and work together correctly.

### Question 13: What is regression testing?

Regression testing checks that newly implemented features do not break previously working functionality.

### Question 14: How did you test ResumeAI?

I used Python's unittest framework and Flask's test client to test routes, form validation, template rendering, static resources and results pages. I also performed manual browser testing.

### Question 15: How many automated tests have you implemented?

The current project contains 40 automated tests covering existing backend and frontend integration behavior.

### Question 16: How do you prevent HTML injection?

I use Jinja2's automatic HTML escaping and explicit escaping where necessary. I also added automated tests to verify that user-provided HTML markup is escaped.

### Question 17: Is the resume analysis currently powered by AI?

Not yet. The current version displays clearly labeled demonstration results. Actual AI integration is planned for a later development phase.

### Question 18: What is the difference between authentication and authorization?

Authentication verifies who a user is, while authorization determines what that user is permitted to access.

### Question 19: Why should passwords be hashed?

Password hashing allows applications to verify passwords without storing their original plaintext values.

### Question 20: What challenges did you face during development?

I encountered template variable issues, macro import errors, incorrect HTML nesting and CSS editor diagnostics. I resolved these problems by debugging templates, correcting component structure and running regression tests.

---

## 33. Skills Acquired During Day 3

### Frontend Skills

- Dynamic HTML rendering.
- Reusable HTML components.
- Template inheritance.
- CSS design systems.
- CSS variables.
- Responsive layouts.
- CSS media queries.
- Dashboard design.
- Authentication page design.
- Results page design.
- JavaScript fundamentals.
- Event handling.
- DOM element selection.
- Mobile navigation.

### Backend Skills

- Flask route organization.
- Dynamic template data.
- Structured Python dictionaries.
- Form validation.
- Error rendering.
- Form data preservation.
- Reusable backend helper functions.

### Software Engineering Skills

- Component-based development.
- DRY principle.
- Separation of concerns.
- Code maintainability.
- Debugging.
- Integration testing.
- Regression testing.
- Manual browser testing.
- Accessibility fundamentals.
- Technical documentation.

---

## 34. Day 3 Achievements

- Converted the existing dashboard into a dynamic Jinja2 application.
- Created reusable parent templates.
- Created reusable navigation and card components.
- Improved the professional SaaS dashboard design.
- Implemented seven workspace navigation pages.
- Added styled backend validation feedback.
- Preserved form inputs after ordinary validation errors.
- Designed login and registration interfaces.
- Created a structured demonstration results page.
- Implemented responsive mobile navigation using JavaScript.
- Expanded automated tests from 20 to 40.
- Reported successful execution of all 40 automated tests.
- Completed all 12 technical learning topics.
- Completed final revision.
- Achieved 98.29% in completed Day 3 assessments.
- Increased cumulative assessment accuracy to 94.24%.

The optional final examination was skipped due to time constraints.

---

## 35. Git and GitHub Backup

### Current Day 3 Commit Status

Pending at the time this documentation was prepared.

### Planned Commit Message

```text
Complete Day 3 Jinja2 frontend, responsive UI and integration tests
```

### Git Commands

```powershell
git status
```

```powershell
git add -A
```

```powershell
git diff --cached --stat
```

```powershell
git commit -m "Complete Day 3 Jinja2 frontend, responsive UI and integration tests"
```

```powershell
git push origin main
```

```powershell
git status
```

### Expected Final Git Status

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

### Commit Record

- Commit ID: Pending
- Push Status: Pending
- GitHub Verification: Pending
- Final Working Tree Status: Pending

Do not mark these as completed until the actual commands succeed.

---

## 36. Day 3 Closing Checklist

- [x] Learn Jinja2 fundamentals.
- [x] Learn variables and expressions.
- [x] Learn conditions and loops.
- [x] Implement template inheritance.
- [x] Create reusable HTML components.
- [x] Improve dashboard design.
- [x] Implement page navigation.
- [x] Display backend validation errors.
- [x] Preserve form data.
- [x] Create login interface.
- [x] Create registration interface.
- [x] Create demonstration results page.
- [x] Implement responsive design.
- [x] Implement mobile navigation.
- [x] Add JavaScript functionality.
- [x] Expand automated test suite.
- [x] Report successful execution of all 40 tests.
- [x] Complete manual integration testing.
- [x] Complete final revision.
- [x] Record final examination as skipped.
- [x] Prepare Day 3 documentation.
- [ ] Save PROJECT_LOG.md.
- [ ] Review staged Git changes.
- [ ] Commit Day 3 changes.
- [ ] Push changes to GitHub.
- [ ] Verify GitHub repository.
- [ ] Verify clean working tree.
- [ ] Officially close Day 3.

---

## 37. Overall Project Development Roadmap

| Day | Development Phase | Status |
|---|---|---|
| Day 1 | Web Fundamentals, HTML and CSS | Completed |
| Day 2 | Flask Backend Development | Completed |
| Day 3 | Jinja2, Professional UI and Integration Testing | Technical work completed; backup pending |
| Day 4 | Database Integration and User Authentication | Pending |
| Day 5 | PDF and DOCX Resume Text Extraction | Pending |
| Day 6 | LLM API Integration | Pending |
| Day 7 | AI Resume Analysis and Career Recommendations | Pending |
| Day 8 | User Dashboard and Analysis History | Pending |
| Day 9 | Security, Testing and Optimization | Pending |
| Day 10 | Documentation, Portfolio and Interview Preparation | Pending |
| Day 11 | Buffer and Improvements | Pending |
| Day 12 | Final Verification and Buffer | Pending |

This roadmap is a planned learning schedule, not a guarantee of completion within a fixed number of days.

---

# DAY 4 PREVIEW

## 38. Next Development Phase

Day 4 — Database Integration and User Authentication

### Planned Learning Topics

1. Introduction to databases.
2. Understanding relational databases.
3. SQL fundamentals.
4. Tables, rows and columns.
5. Primary keys and foreign keys.
6. CRUD operations.
7. Introduction to ORM.
8. SQLAlchemy fundamentals.
9. Database configuration.
10. TiDB and MySQL-compatible connectivity.
11. User database model.
12. Secure password hashing.
13. User registration.
14. User login.
15. Session management.
16. User logout.
17. Authentication-protected routes.
18. Authentication validation.
19. Database and authentication testing.
20. Documentation and GitHub backup.

The exact topic count and implementation sequence may be adjusted based on learning progress.

### Expected Day 4 Outcome

Transform the current login and registration interface previews into a functioning authentication system connected to a database.

### Security Requirements

- Hash passwords securely.
- Do not store plaintext passwords.
- Use environment variables for secrets.
- Validate user inputs.
- Protect authentication sessions.
- Implement appropriate CSRF protection.
- Prevent duplicate accounts.
- Avoid committing database credentials.
- Use dummy accounts during development.

---

## 39. Day 3 Final Summary

Day 3 focused on advanced frontend development and frontend-backend integration.

The application progressed from a basic Flask dashboard into a professional, responsive, multi-page web application with dynamic Jinja2 templates, reusable components, improved validation feedback, authentication interface previews and structured demonstration results.

JavaScript was introduced to implement interactive mobile navigation.

The automated test suite was expanded from 20 to 40 tests, with all tests reported as passing.

### Final Learning Statistics

- Technical Topics Completed: 12
- Final Revision: Completed
- Final Examination: Skipped
- Day 3 Assessment Score: 115/117
- Day 3 Assessment Accuracy: 98.29%
- Cumulative Assessment Score: 262/278
- Cumulative Assessment Accuracy: 94.24%
- Automated Tests: 40/40 reported passing
- New Application Files: 10
- New Python Packages: 0

### Current Application Stage

Functional frontend and Flask backend prototype with clearly labeled demonstration results.

Real database integration, authentication, document extraction and AI analysis remain pending.

### Day 3 Status

Technical implementation and learning completed.

Documentation saving and GitHub backup remain to be verified.

### Next Step

Complete the Day 3 Git commit and GitHub push.

Then begin Day 4: Database Integration and User Authentication.

---

# END OF DAY 3 DOCUMENTATION

---

---

# DAY 4 — Database, User Authentication and Security

## 1. General Information

- Project: AI-Powered Resume Analyzer & Career Guidance Website
- Application Name: ResumeAI
- Developer: Sai Karthikeya Kataram
- Target Role: AI Engineer
- Day 4 Started: 29 December 2026
- Day 4 Implementation Completed: 30 December 2026
- Learning Approach: 40% Theory and 60% Implementation
- Development Environment: VS Code
- Operating System: Windows
- Python Version: 3.13.17
- Virtual Environment: .venv
- Version Control: Git and GitHub
- Branch: main
- Repository:
  https://github.com/SaiKarthikeya-Kataram/AI-Resume-Analyzer

### Day 4 Objective

Build a functional database-backed authentication system
for ResumeAI, allowing users to register, log in, maintain
authenticated sessions, log out and securely access
protected application pages.

Implement authentication security and automated testing
without affecting existing database records.

---

## 2. Day 4 Topic Completion

| No. | Topic | Status |
|-----|-------|--------|
| 1 | Introduction to Databases | Completed |
| 2 | Relational Databases and DBMS | Completed |
| 3 | SQL Fundamentals | Completed |
| 4 | Tables and Data Types | Completed |
| 5 | Keys and Constraints | Completed |
| 6 | CRUD Operations | Completed |
| 7 | Object Relational Mapping | Completed |
| 8 | SQLAlchemy | Completed |
| 9 | Database Dependencies | Completed |
| 10 | TiDB Cloud Configuration | Completed |
| 11 | User Database Model | Completed |
| 12 | Password Hashing | Completed |
| 13 | User Registration | Completed |
| 14 | User Login | Completed |
| 15 | Session Management | Completed |
| 16 | User Logout | Completed |
| 17 | Protected Routes and Personalization | Completed |
| 18 | Authentication Security | Completed |
| 19 | Database and Authentication Testing | Completed |
| 20 | Day 4 Revision | Completed |
| 21 | PROJECT_LOG.md Update | In Progress |
| 22 | Git Commit and GitHub Push | Pending |

---

## 3. Technologies Learned and Used

| Technology | Purpose |
|------------|---------|
| Python | Backend programming |
| Flask | Web application framework |
| SQL | Database queries and operations |
| SQLite | SQL practice and isolated automated testing |
| TiDB Cloud | Persistent relational database |
| SQLAlchemy | SQL toolkit and ORM |
| Flask-SQLAlchemy | Flask database integration |
| PyMySQL | MySQL-compatible database driver |
| python-dotenv | Environment variable management |
| Werkzeug Security | Password hashing and verification |
| Flask-WTF | CSRF protection |
| Flask-Limiter | Request rate limiting |
| Jinja2 | Dynamic HTML rendering |
| HTML | Authentication forms and page structure |
| CSS | Authentication and security page styling |
| JavaScript | Existing responsive navigation |
| unittest | Automated testing |
| unittest.mock | Mocking application dependencies |
| Git | Local version control |
| GitHub | Remote project repository |

---

## 4. Database Fundamentals Learned

### Database

An organized collection of data that can be stored,
retrieved, updated and managed.

### DBMS

Database Management System.

Software used to manage databases.

### RDBMS

Relational Database Management System.

Stores related data using relational tables.

### SQL

Structured Query Language.

Used to create, retrieve, update and delete database data.

### Important Database Concepts

- Tables
- Rows
- Columns
- Records
- Database schemas
- Relationships
- Primary keys
- Foreign keys
- Unique constraints
- NOT NULL constraints
- Default values
- Auto-increment
- Database transactions
- Data integrity
- Database normalization fundamentals

### SQL Data Types Studied

- INT
- VARCHAR
- TEXT
- FLOAT
- DECIMAL
- BOOLEAN
- DATE
- DATETIME
- TIMESTAMP

---

## 5. SQL and CRUD Practice

Created:

    sql_practice.py

Used Python's built-in SQLite module with an
in-memory database for safe SQL practice.

Practiced with dummy user and analysis records.

### CRUD Operations

CRUD stands for:

- Create
- Read
- Update
- Delete

### SQL Commands Practiced

- CREATE TABLE
- INSERT INTO
- SELECT
- UPDATE
- DELETE
- WHERE
- ORDER BY
- COUNT
- AVG
- JOIN

### SQLAlchemy CRUD Equivalents

Create:

    db.session.add(object)
    db.session.commit()

Read:

    db.session.execute(select(Model))

Update:

    object.attribute = new_value
    db.session.commit()

Delete:

    db.session.delete(object)
    db.session.commit()

### Transactions

commit():
Saves changes made during a transaction.

rollback():
Reverses uncommitted transaction changes.

### SQL Practice Result

- Dummy users: 4
- Dummy analysis records: 5
- Practical verification: 12/12 passed

---

## 6. ORM and SQLAlchemy

### ORM

Object Relational Mapping.

Allows developers to interact with relational databases
using programming language objects instead of writing
every database operation as raw SQL.

### SQLAlchemy Concepts Learned

- Models
- Database engines
- Database connections
- Sessions
- Queries
- Columns
- Data types
- Constraints
- Transactions
- Exception handling
- Connection pooling
- Database initialization

### Important Functions

    db.init_app(app)

    db.create_all()

    db.session.add()

    db.session.execute()

    db.session.get()

    db.session.commit()

    db.session.rollback()

    db.session.remove()

### Benefits

- Cleaner database interaction
- Reusable database models
- Improved maintainability
- Parameterized queries
- Reduced repetitive SQL code
- Easier integration with Flask

ORM usage helps prevent SQL injection when queries
are constructed safely. It does not automatically
make every possible database operation secure.

---

## 7. Database Dependencies Installed

Commands executed inside the virtual environment:

    python -m pip install "SQLAlchemy>=2.0,<3.0" Flask-SQLAlchemy PyMySQL python-dotenv Flask-WTF

    python -m pip install Flask-Limiter

Dependency verification:

    python -m pip check

Dependency documentation:

    python -m pip freeze | Set-Content -Encoding ascii requirements.txt

Result:

- Required packages installed successfully.
- Package imports verified.
- requirements.txt updated.
- No broken requirements reported.

Exact installed dependency versions are maintained
in requirements.txt.

---

## 8. TiDB Cloud Configuration

### Database Provider

TiDB Cloud Starter

### Configuration

- Cluster Name: resumeai-db
- Database Name: resumeai
- Cloud Provider: AWS
- Region: Singapore
- Region Identifier: ap-southeast-1
- Database Port: 4000
- Database Compatibility: MySQL
- Connection Driver: PyMySQL
- Database Version Observed:
  8.0.11-TiDB-v8.5.3-serverless
- Connection Type: Public endpoint with IP access configuration
- TLS Certificate Verification: Enabled
- TLS Hostname Verification: Enabled

### Configuration Steps

1. Created a TiDB Cloud Starter cluster.
2. Configured database access.
3. Allowed the development machine's IP address.
4. Created the resumeai database.
5. Downloaded the public CA certificate.
6. Created the certs directory.
7. Configured database credentials using .env.
8. Implemented database.py.
9. Tested the database connection.
10. Integrated the database with Flask-SQLAlchemy.
11. Created the users table.

### Certificate File

    certs/isrgrootx1.pem

The CA certificate is public and is not a private
database credential.

### Database Connection Features

- SQLAlchemy URL.create()
- Environment-based credentials
- TLS certificate verification
- TLS identity verification
- Connection timeout
- Connection health checking
- Connection recycling
- Database exception handling
- Connection disposal after standalone testing

### Connection Verification Command

    python database.py

### Observed Successful Output

    Connecting to TiDB...
    Database connection successful!
    Connection test: 1
    Database name: resumeai
    Database version: 8.0.11-TiDB-v8.5.3-serverless

### Database Status

- TiDB connection: Successful
- Database creation: Successful
- Flask database integration: Successful
- User table creation: Successful
- User registration persistence: Successful

Cloud usage and billing limits must continue to be
monitored. A free-tier configuration does not guarantee
that all future usage will remain free.

---

## 9. Environment Variables and Secret Management

Created or updated:

    .env
    .env.example
    .gitignore

### Private Environment Variables

The .env file contains the actual values for:

    DB_HOST
    DB_PORT
    DB_USER
    DB_PASSWORD
    DB_NAME
    DB_CA_PATH
    SECRET_KEY

Actual database credentials and secret keys must
never be included in public project documentation.

### Public Environment Template

Contents of .env.example:

    DB_HOST=your-tidb-host
    DB_PORT=4000
    DB_USER=your-database-username
    DB_PASSWORD=your-database-password
    DB_NAME=resumeai
    DB_CA_PATH=certs/isrgrootx1.pem
    SECRET_KEY=your-secret-key-here

### Secret Key Generation

    python -c "import secrets; print(secrets.token_hex(32))"

### Important Security Rules

- Never commit .env.
- Never expose database passwords.
- Never expose the actual Flask secret key.
- Never commit private resume documents.
- Use placeholders in .env.example.
- Rotate credentials if they are accidentally exposed.
- Keep the virtual environment outside version control.

### Git Ignore Verification Commands

    git check-ignore -v .env

    git ls-files -- .env

    git check-ignore .env.example

Expected behavior:

- .env is ignored.
- .env is not tracked.
- .env.example is not ignored.

Final secret verification will be repeated before
the Day 4 GitHub push.

---

## 10. Database Connection Module

Created:

    database.py

### Responsibilities

- Load environment variables.
- Create the database connection URL.
- Configure TLS connection arguments.
- Initialize the SQLAlchemy extension.
- Test the database connection.
- Handle configuration and connection errors.

### Important Functions

    get_database_url()

    get_connect_args()

    test_connection()

### SQL Queries Used for Connection Testing

    SELECT 1;

    SELECT DATABASE();

    SELECT VERSION();

### Error Handling

- SQLAlchemyError
- KeyError
- ValueError
- OSError

The standalone connection test avoids printing
database passwords or complete connection URLs.

---

## 11. User Database Model

Created:

    models.py

Implemented:

    class User(db.Model)

Table name:

    users

### Database Schema

| Column | Data Type | Constraints |
|--------|-----------|-------------|
| id | INT | Primary Key, Auto Increment |
| name | VARCHAR(100) | NOT NULL |
| email | VARCHAR(255) | UNIQUE, NOT NULL |
| password_hash | VARCHAR(255) | NOT NULL |
| created_at | DATETIME | NOT NULL, Default Current Timestamp |

### Important User Model Methods

    set_password(password)

    check_password(password)

    __repr__()

### Table Creation

Executed within the Flask application context:

    db.create_all()

### Database Verification

    DESCRIBE users;

Verified:

- Primary key
- Auto-increment
- Unique email constraint
- Required fields
- Password hash column
- Automatic creation timestamp

The users table was successfully created and verified
in TiDB Cloud.

---

## 12. Password Hashing

Created:

    password_practice.py

### Concepts Learned

- Plaintext passwords
- Password hashing
- Password verification
- Salt
- One-way hashing
- Difference between hashing and encryption

### Werkzeug Functions

    generate_password_hash(password)

    check_password_hash(password_hash, password)

### Implementation

The User model hashes passwords before storing them.

During login, the supplied password is verified
against the stored password hash.

### Practical Verification

- Same password generated different salted hashes.
- Correct password verification returned True.
- Incorrect password verification returned False.
- User model password methods worked successfully.
- Plaintext passwords were not stored.

### Result

Password hashing practical checks: 7/7 passed.

A dummy user record was created in TiDB.

Verified that the stored password was a hash rather
than the original plaintext password.

The dummy password is intentionally omitted from
this public project documentation.

---

## 13. User Registration

Updated:

    app.py
    templates/register.html
    templates/login.html
    templates/index.html
    static/css/style.css

### Registration Route

    /register

Supported methods:

    GET
    POST

### Registration Form Fields

- Full Name
- Email Address
- Password
- Confirm Password
- CSRF Token

### Registration Validation

- Required fields cannot be empty.
- Name must not exceed 100 characters.
- Email must have a valid basic format.
- Email must not exceed 255 characters.
- Email is normalized to lowercase.
- Leading and trailing email spaces are removed.
- Password must contain at least 8 characters.
- Password must not exceed 128 characters.
- Password and confirmation must match.
- Duplicate email addresses are rejected.
- CSRF token is validated.

### Registration Workflow

1. User submits the registration form.
2. Flask receives the form data.
3. Input is validated.
4. Existing email is checked.
5. A User object is created.
6. Password is hashed.
7. User is added to the database session.
8. Database transaction is committed.
9. Success message is displayed.
10. User is redirected to the login page.

### Database Error Handling

- IntegrityError
- SQLAlchemyError
- Database rollback
- User-friendly error messages

### Registration Verification

- Valid registration: Passed
- Duplicate registration rejection: Passed
- Invalid email rejection: Passed
- Empty field rejection: Passed
- Short password rejection: Passed
- Password mismatch rejection: Passed
- Password hashing: Passed
- Database persistence: Passed
- Login redirection: Passed

Overall registration verification: 11/11 passed.

---

## 14. User Login

Updated:

    app.py
    templates/login.html
    tests/test_app.py

### Login Route

    /login

Supported methods:

    GET
    POST

### Login Workflow

1. User submits email and password.
2. Flask validates the CSRF token.
3. Email is normalized.
4. Required fields and lengths are validated.
5. SQLAlchemy searches for the user.
6. Password hash is verified.
7. Existing session data is cleared.
8. Authenticated user ID is stored in the session.
9. User is redirected to the dashboard.

### Login Security

Invalid credentials return a generic message:

    Invalid email or password.

This avoids explicitly identifying whether an
email address exists during login.

### Login Verification

- Correct credentials: Passed
- Incorrect password: Rejected
- Unknown email: Rejected
- Empty email: Rejected
- Empty password: Rejected
- Uppercase email normalization: Passed
- Dashboard redirection: Passed
- Registration compatibility: Passed
- Regression testing: Passed

Overall login verification: 9/9 passed.

---

## 15. Session Management

### Concepts Learned

- HTTP is stateless.
- Cookies maintain browser-side information.
- Flask sessions maintain authenticated state.
- Default Flask session cookies are signed.
- Signed cookies are not encrypted.
- Passwords must never be stored in sessions.

### Session Creation

    session.clear()
    session.permanent = True
    session["user_id"] = user.id

### Session Retrieval

    user_id = session.get("user_id")

### Session Configuration

| Setting | Value |
|---------|-------|
| SESSION_COOKIE_NAME | resumeai_session |
| SESSION_COOKIE_HTTPONLY | True |
| SESSION_COOKIE_SAMESITE | Lax |
| SESSION_COOKIE_SECURE | False |
| PERMANENT_SESSION_LIFETIME | 30 minutes |
| SESSION_REFRESH_EACH_REQUEST | True |

### Configuration Explanation

HttpOnly:
Prevents normal JavaScript access to the session cookie.

SameSite:
Helps restrict cookies in cross-site requests.

Secure:
Restricts cookies to HTTPS when enabled.

Secure is currently disabled because development
uses local HTTP.

Permanent Session Lifetime:
Configured for 30 minutes with session refresh enabled.

### Session Verification

- Session cookie created.
- User ID stored.
- Cookie visible in browser developer tools.
- HttpOnly verified.
- SameSite verified.
- Session persisted during page refresh.
- Session persisted during navigation.
- Configured session lifetime verified.

Overall session verification: 10/10 passed.

Actual 30-minute expiration was not tested by waiting
for the complete expiration period.

---

## 16. User Logout

Implemented:

    /logout

Allowed method:

    POST

### Logout Workflow

1. User clicks the Logout button.
2. Browser submits a POST request.
3. CSRF token is validated.
4. Flask clears authenticated session data.
5. Logout success message is generated.
6. User is redirected to the login page.
7. Protected pages become inaccessible.

### Logout Implementation

    session.clear()

### Security Features

- POST-based logout
- CSRF protection
- Session clearing
- Protected route enforcement

### Logout Verification

- Logout button displayed.
- Logout request successful.
- Authentication removed.
- Login redirection successful.
- Direct GET logout request rejected with 405.
- User can log in again.
- Existing application functionality retained.

Overall logout verification: 12/12 passed.

A session cookie may remain after logout because
Flask can store flash messages and CSRF information.
The authenticated user ID must be removed.

Server-side revocation of previously stolen signed
session cookies has not been implemented.

---

## 17. Protected Routes and Personalization

### Concepts Learned

Authentication:
Verifies the identity of a user.

Authorization:
Determines whether a user has permission to access
a resource.

### Implemented Functions

    load_logged_in_user()

    login_required()

### Flask Request Context

    g.user

The application loads the authenticated user from
the database before processing requests.

### Decorators Used

    @app.before_request

    @login_required

    @wraps(view_function)

### Protected Routes

1. /
2. /analyze
3. /overview
4. /skill-gaps
5. /career-roadmap
6. /interview-prep
7. /history
8. /settings
9. /history/<int:analysis_id>
10. /user/<name>

### Personalization Features

- Dynamic username
- Dynamic email address
- Profile avatar using the user's initial
- Personalized welcome message
- Logout button
- Guest access restrictions

### Files Updated

    app.py
    templates/components/sidebar.html
    templates/overview.html
    static/css/style.css
    tests/test_app.py

### Verification

- All 12 manual protected-route checks passed.
- Added 10 automated authentication-related
  regression tests.
- Total regression tests increased from 40 to 50.
- All 50 automated tests passed.

Note:
Protected routes currently enforce authentication.
Resource-level ownership checks for stored resume
analyses will be implemented when persistent
analysis history is added.

---

## 18. Authentication Security

Created:

    security.py
    templates/security_error.html

Updated:

    app.py
    static/css/style.css
    requirements.txt

### 18.1 CSRF Protection

CSRF stands for Cross-Site Request Forgery.

Implemented global protection using:

    CSRFProtect(app)

Added hidden CSRF tokens to POST forms.

Protected forms include:

- Registration
- Login
- Resume analysis
- Logout

Missing or invalid tokens return HTTP 400.

### 18.2 Rate Limiting

Implemented using Flask-Limiter.

Login:

    5 POST requests per minute per IP address

Registration:

    3 POST requests per minute per IP address

Exceeding these limits returns HTTP 429.

Rate-limit counters currently use in-memory storage.

### 18.3 Security Headers

Implemented:

    X-Content-Type-Options: nosniff

    X-Frame-Options: DENY

    Referrer-Policy: no-referrer

    Content-Security-Policy

    Cache-Control: no-store

Cache-Control is applied to non-static responses.

### Content Security Policy

    default-src 'self';
    script-src 'self';
    style-src 'self';
    img-src 'self' data:;
    object-src 'none';
    frame-ancestors 'none';
    base-uri 'self';
    form-action 'self'

### 18.4 Input Validation

Implemented or retained:

- Required field validation
- Email normalization
- Email format validation
- Password length restrictions
- Name length restrictions
- Duplicate email checks
- Resume consent validation
- Resume input validation
- File extension validation
- Maximum request size

### 18.5 Request Size Limit

    MAX_CONTENT_LENGTH = 5 * 1024 * 1024

Maximum total request size: 5 MiB.

Oversized requests return HTTP 413.

The limit applies to the entire request, including
multipart form overhead.

### 18.6 Security Logging

Implemented logging for:

- Invalid login attempts
- Successful login
- Successful registration
- Logout
- CSRF validation failures
- Rate-limit violations
- Database failures
- Resume validation failures
- Oversized requests

Passwords, secret keys and resume text must not
be included in application logs.

### 18.7 Custom Security Error Pages

Implemented user-friendly pages for:

- HTTP 400: Invalid Security Token
- HTTP 429: Too Many Requests
- HTTP 413: Request Too Large for guest requests

### 18.8 Manual Security Testing

| Test | Result |
|------|--------|
| Login rate limiting | Passed |
| Login after rate-limit expiration | Passed |
| Registration rate limiting | Passed |
| CSRF protection | Passed |
| Security response headers | Passed |
| Protected route restrictions | Passed |
| Website functionality | Passed |
| Final regression testing | Passed |

Registration HTTP 429 was confirmed manually.
The exact request threshold was subsequently
verified through automated testing.

Additional verification:

- Website functionality checks: 10/10
- Final regression verification: 5/5
- Automated regression tests: 50/50

---

## 19. Database and Authentication Testing

Created:

    tests/test_auth.py

Updated:

    app.py

Retained:

    tests/test_app.py

### Testing Objective

Test real database operations and authentication
behavior without modifying existing TiDB user records.

### Testing Architecture

Normal application mode:

    Flask -> SQLAlchemy -> TiDB Cloud

Automated testing mode:

    Flask -> SQLAlchemy -> SQLite in-memory database

### Testing Environment Variable

    RESUMEAI_TESTING

Testing mode is enabled using:

    $env:RESUMEAI_TESTING = "1"

Testing database:

    sqlite:///:memory:

### Testing Safety Measures

- Separate temporary SQLite database.
- Dedicated testing secret key.
- Testing mode must be explicitly enabled.
- Database engine checked before creating tables.
- Database engine checked before deleting tables.
- Non-SQLite databases rejected by authentication tests.
- Temporary tables removed after each test.
- Rate-limit counters reset between tests.
- Existing TiDB records are not intentionally modified.
- Direct app.py server startup blocked in testing mode.

The direct startup guard does not cover every possible
WSGI or Flask CLI deployment method. Testing mode
must never be enabled in production.

### Testing Concepts Learned

- Unit testing
- Integration testing
- Regression testing
- Test isolation
- Test databases
- Test fixtures
- Mocking
- Assertions
- Test setup
- Test cleanup
- Positive testing
- Negative testing

### Important Testing Functions

    setUp()

    cleanup_database()

    create_user()

    count_users()

    get_csrf_token()

    register_user()

    login_user()

    limiter.reset()

    assertEqual()

    assertTrue()

    assertFalse()

    assertIn()

    assertNotIn()

    assertRaises()

    subTest()

---

## 20. Complete List of 30 New Automated Tests

### Category 1: Database and User Model

1. test_database_isolation
2. test_create_user_model
3. test_password_is_hashed
4. test_password_verification
5. test_database_unique_email_constraint

Result: 5/5 passed.

### Category 2: User Registration

6. test_successful_registration
7. test_duplicate_registration
8. test_invalid_registration_email
9. test_missing_registration_name
10. test_short_registration_password
11. test_registration_password_mismatch
12. test_registration_email_normalization

Result: 7/7 passed.

### Category 3: User Login

13. test_successful_login
14. test_login_wrong_password
15. test_login_unknown_email
16. test_login_missing_email
17. test_login_missing_password
18. test_login_email_normalization

Result: 6/6 passed.

### Category 4: Sessions and Logout

19. test_session_is_permanent
20. test_session_persists_between_requests
21. test_logout_clears_authenticated_session
22. test_guest_cannot_access_protected_routes

Result: 4/4 passed.

### Category 5: CSRF Protection

23. test_login_without_csrf_token
24. test_registration_without_csrf_token
25. test_logout_without_csrf_token
26. test_invalid_csrf_token

Result: 4/4 passed.

### Category 6: Rate Limiting

27. test_login_rate_limit
28. test_registration_rate_limit

Result: 2/2 passed.

### Category 7: Security Headers and Cookies

29. test_security_response_headers
30. test_session_cookie_security

Result: 2/2 passed.

---

## 21. Final Automated Test Results

| Category | Passed | Total |
|----------|--------|-------|
| Existing regression tests | 50 | 50 |
| Database and User model | 5 | 5 |
| User registration | 7 | 7 |
| User login | 6 | 6 |
| Sessions and logout | 4 | 4 |
| CSRF protection | 4 | 4 |
| Rate limiting | 2 | 2 |
| Security headers and cookies | 2 | 2 |
| TOTAL | 80 | 80 |

### Test Result Summary

- Existing regression tests: 50
- New authentication tests: 30
- Total automated tests: 80
- Passed: 80
- Failed: 0
- Reported test pass rate: 100%
- Topic 19 implementation checks: 11/11

The developer confirmed successful execution of all
80 tests in the local development environment.

### Test Suite Growth

- Day 2: 20 automated tests
- Day 3: 40 automated tests
- Day 4 intermediate: 50 automated tests
- Day 4 final: 80 automated tests

Increase from Day 3 to Day 4: 100%.

Increase from 50 to 80 tests: 60%.

A 100% test pass rate does not mean 100% source-code
coverage or guarantee the absence of vulnerabilities.

---

## 22. Important Commands Executed

### Activate Virtual Environment

    .\.venv\Scripts\Activate.ps1

### Install Database Dependencies

    python -m pip install "SQLAlchemy>=2.0,<3.0" Flask-SQLAlchemy PyMySQL python-dotenv Flask-WTF

### Install Rate Limiter

    python -m pip install Flask-Limiter

### Update Dependencies

    python -m pip freeze | Set-Content -Encoding ascii requirements.txt

### Verify Dependencies

    python -m pip check

### SQL Practice

    python sql_practice.py

### Password Hashing Practice

    python password_practice.py

### Database Connection

    python database.py

### Start Application

    python app.py

### Stop Application

    Ctrl + C

### Syntax Verification

    python -m py_compile app.py security.py database.py models.py tests/test_app.py tests/test_auth.py

### Enable Isolated Testing

    $env:RESUMEAI_TESTING = "1"

### Verify Test Database

    python -c "from app import app; from database import db; ctx = app.app_context(); ctx.push(); print(db.engine.url); ctx.pop()"

Expected:

    sqlite:///:memory:

### Run Authentication Tests

    python -m unittest discover -s tests -p "test_auth.py" -v

Expected final result:

    Ran 30 tests
    OK

### Run Complete Test Suite

    python -m unittest discover -s tests -v

Expected final result:

    Ran 80 tests
    OK

### Disable Testing Mode

    Remove-Item Env:RESUMEAI_TESTING

### Verify Normal Database Connection

    python database.py

### Test CSRF Protection

    curl.exe -i -X POST http://127.0.0.1:5000/logout

Expected:

    HTTP 400 BAD REQUEST

### Git Status

    git status --short

---

## 23. Errors Encountered and Solutions

### Error 1: Demo Results Regression Test Failure

Problem:

The expected sentence was present in the HTML,
but template whitespace caused the assertion to fail.

Solution:

Normalized response whitespace before checking
the expected sentence.

    normalized_data = b" ".join(response.data.split())

Result:

Regression test passed.

### Error 2: Python Indentation Error in Tests

Problem:

Incorrect indentation while updating setUp()
and test functions.

Solution:

Corrected the class and function indentation
using the complete test file structure.

Result:

Tests executed successfully.

### Error 3: Database Configuration Files in Wrong Folder

Problem:

Some database configuration files were initially
created inside the tests directory.

Solution:

Moved the required application files and
configuration files into the project root.

Result:

Correct project structure restored.

### Error 4: TiDB OperationalError 1105

Problem:

Initial database connection attempt failed.

Solution:

Reviewed connection configuration, credentials,
TLS certificate and database access settings.

Retested the database connection.

Result:

Database connection succeeded.

The exact original cause was not conclusively identified.

### Error 5: Missing Flask Database Initialization

Problem:

The SQLAlchemy extension was not correctly
initialized with the Flask application.

Solution:

    db.init_app(app)

Result:

Flask database integration worked.

### Error 6: User Model AttributeError

Problem:

User object did not contain the expected
set_password() method.

Solution:

Replaced models.py with the complete User model,
including password hashing and verification methods.

Result:

Password methods worked successfully.

### Error 7: get_dashboard NameError

Problem:

A partial app.py update omitted the
get_dashboard() function.

Solution:

Restored the complete app.py file, preserving
existing dashboard and authentication functions.

Result:

Dashboard functionality restored.

### Error 8: Login HTTP 405

Problem:

POST requests to the login route were rejected.

Solution:

Reviewed the login route configuration and ensured
that both GET and POST methods were supported.

Restarted the Flask application.

Result:

Login worked successfully.

### Error 9: Outdated Login Regression Test

Problem:

An existing test expected the old Preview Mode
text after functional login was implemented.

Solution:

Updated the test to verify the functional
login page instead of the obsolete preview state.

Result:

All 40 regression tests passed.

### Error 10: Flask Application NameError

Problem:

The app object was referenced before it
was initialized during session configuration.

Solution:

Restored the correct initialization order
in app.py.

Result:

Session configuration worked.

### Error 11: Protected Route Test Failures

Problem:

Several routes were missing the login_required
decorator after partial code changes.

Solution:

Restored the complete app.py file with
authentication protection on all intended routes.

Result:

All 50 automated regression tests passed.

### Error 12: Empty Custom Security Error Page

Problem:

CSRF rejection returned HTTP 400, but the
response body was empty.

The browser also displayed a generic HTTP 429 page.

Solution:

Replaced and saved the complete
templates/security_error.html file.

Retested the CSRF response using curl.exe.

Result:

Custom HTTP 400 error page rendered successfully.
Custom HTTP 429 page was also confirmed working.

### Known Warning: Temporary File ResourceWarning

A temporary-file ResourceWarning was previously
observed during oversized request testing.

The automated tests continued to pass.

The underlying resource cleanup issue has not
been conclusively resolved and should be reviewed
during final security and testing work.

### Important Testing Note

The simulated HTTP 500 traceback is intentional
and is generated by the internal server error test.

It is not a failed test when unittest reports OK.

---

## 24. Files Created During Day 4

    database.py

    models.py

    security.py

    sql_practice.py

    password_practice.py

    certs/isrgrootx1.pem

    templates/security_error.html

    tests/test_auth.py

    .env

The .env file is private and must not be committed.

---

## 25. Existing Files Updated During Day 4

    app.py

    requirements.txt

    .env.example

    templates/register.html

    templates/login.html

    templates/index.html

    templates/overview.html

    templates/components/sidebar.html

    static/css/style.css

    tests/test_app.py

    PROJECT_LOG.md

Existing .gitignore protections were retained
and reviewed.

---

## 26. Relevant Project Directory Structure

AI-Resume-Analyzer/
    .venv/
    .env
    .env.example
    .gitignore
    app.py
    database.py
    models.py
    security.py
    sql_practice.py
    password_practice.py
    requirements.txt
    README.md
    LICENSE
    PROJECT_LOG.md

    certs/
        isrgrootx1.pem

    templates/
        base.html
        auth_base.html
        index.html
        overview.html
        feature_page.html
        login.html
        register.html
        results.html
        security_error.html

        components/
            sidebar.html
            macros.html

    static/
        css/
            style.css

        js/
            navigation.js

    tests/
        test_app.py
        test_auth.py

This is the relevant application structure.
Generated caches and other local files are omitted.

---

## 27. Features Successfully Implemented

- Persistent TiDB database connection
- SQLAlchemy database integration
- User database model
- Unique email constraint
- Secure password hashing
- Password verification
- Functional user registration
- Functional user login
- Email normalization
- Registration input validation
- Login input validation
- Database transaction handling
- Database rollback on failures
- Session management
- Session cookie configuration
- Functional logout
- POST-based logout
- Protected application routes
- Personalized dashboard
- Personalized sidebar
- Dynamic username and email
- Profile avatar
- CSRF protection
- Login rate limiting
- Registration rate limiting
- Security response headers
- Content Security Policy
- Custom security error pages
- Security logging
- Isolated SQLite testing
- Database model testing
- Registration testing
- Login testing
- Session testing
- CSRF testing
- Rate-limit testing
- Cookie security testing
- Complete regression testing

---

## 28. Day 4 Theory Quiz Performance

| Topic | Score |
|-------|-------|
| Introduction to Databases | 5/5 |
| Relational Databases and DBMS | 8/8 |
| SQL Fundamentals | 10/10 |
| Tables and Data Types | 10/10 |
| Keys and Constraints | 10/10 |
| CRUD Operations | 14/15 |
| ORM | 10/10 |
| SQLAlchemy | 15/15 |
| User Database Model | 10/10 |
| Session Management | 8/10 |
| TOTAL | 100/103 |

### Day 4 Accuracy

    100 / 103 * 100 = 97.09%

### Retest

CRUD Operations retest:

    2/2 passed

Retest marks are not added to the original
cumulative theory score.

### Quiz Policy

Theory quizzes were used for selected conceptual topics.

Implementation-only topics did not require final quizzes.

The Protected Routes theory quiz was skipped
at the developer's request.

Skipped quizzes are not counted as zero marks.

---

## 29. Overall Learning Performance

| Day | Subject | Marks | Accuracy |
|-----|---------|-------|----------|
| Day 1 | Web Development | 69/75 | 92.00% |
| Day 2 | Flask and Backend | 78/86 | 90.70% |
| Day 3 | Jinja2 and Frontend | 115/117 | 98.29% |
| Day 4 | Database and Authentication | 100/103 | 97.09% |
| TOTAL | All Completed Quizzes | 362/381 | 95.01% |

Retests and skipped quizzes are excluded.

---

## 30. Interview Preparation Notes

### Q1. What is a database?

An organized collection of data that can be
stored, retrieved and managed efficiently.

### Q2. What is SQL?

Structured Query Language used to interact
with relational databases.

### Q3. What is a primary key?

A column or combination of columns that
uniquely identifies a database record.

### Q4. What is a foreign key?

A constraint that references a key in a
related or self-referencing table.

### Q5. What is CRUD?

Create, Read, Update and Delete.

### Q6. What is ORM?

Object Relational Mapping allows applications
to interact with databases through objects.

### Q7. Why did you use SQLAlchemy?

To simplify database operations, define models,
manage transactions and integrate relational
database access with Python and Flask.

### Q8. Why did you use TiDB?

To provide a persistent cloud-hosted,
MySQL-compatible relational database.

### Q9. What is password hashing?

A one-way transformation of a password into
a stored representation used for verification.

### Q10. Why not store plaintext passwords?

A database leak would expose the original
passwords directly.

Password hashing makes recovering passwords
more difficult.

### Q11. What is authentication?

The process of verifying a user's identity.

### Q12. What is authorization?

The process of determining whether an
authenticated user can access a resource.

### Q13. How does Flask maintain authentication?

The application stores the authenticated
user ID in a signed session cookie and loads
the corresponding user for protected requests.

### Q14. What is CSRF?

Cross-Site Request Forgery tricks an authenticated
browser into submitting an unwanted request.

### Q15. How did you prevent CSRF?

By implementing Flask-WTF CSRF protection
and validating tokens on POST requests.

### Q16. What is rate limiting?

Restricting the number of requests allowed
within a specified time period.

### Q17. How did you reduce repeated login attempts?

By limiting login POST requests to five
per minute per IP address.

### Q18. What is SQL injection?

An attack in which untrusted input changes
the intended structure of a SQL query.

### Q19. How did you reduce SQL injection risk?

By using SQLAlchemy query construction
and parameterized database operations.

### Q20. What is a protected route?

A route that requires authentication or
other authorization before granting access.

### Q21. Why did you use SQLite for testing?

To isolate temporary automated test records
from persistent TiDB user records.

### Q22. What is regression testing?

Testing existing functionality after changes
to detect newly introduced failures.

### Q23. What is integration testing?

Testing whether multiple application
components work correctly together.

### Q24. What is the difference between
commit() and rollback()?

commit() saves transaction changes.

rollback() reverses uncommitted changes.

### Q25. How did you secure database credentials?

By storing credentials in environment variables,
excluding .env from Git and enabling TLS
verification for the database connection.

### Q26. What happens when a user logs out?

The application clears authenticated session data
and redirects the user to the login page.

### Q27. What are your project's testing achievements?

Implemented 80 automated tests covering
application functionality, authentication,
database models, validation and security behavior.

All 80 tests passed in local testing.

---

## 31. Current Application Status

### Working Features

- Responsive frontend
- Flask backend
- Jinja2 templates
- User registration
- User login
- User logout
- TiDB database persistence
- Password hashing
- Session management
- Protected routes
- Personalized dashboard
- Resume upload form
- Resume text input
- Target job role input
- Consent validation
- File extension validation
- Request size validation
- Sample analysis results
- Security headers
- CSRF protection
- Rate limiting
- Custom security error pages
- Automated testing

### Current Application URL

    http://127.0.0.1:5000

### Important Clarification

Resume analysis results are still demonstration data.

The displayed sample match score of 85% is not
a real AI-generated resume evaluation.

Actual resume parsing and AI analysis have not
yet been implemented.

---

## 32. Known Limitations and Pending Improvements

### Resume Processing

- Actual PDF text extraction is pending.
- Actual DOCX text extraction is pending.
- File extension checks do not verify file contents.
- Invalid or corrupted document handling is pending.
- Scanned PDF handling is pending.
- Resume text length and processing limits need review.

### Artificial Intelligence

- OpenAI API integration is pending.
- Real skill extraction is pending.
- Real skill-gap analysis is pending.
- AI-generated career roadmaps are pending.
- AI-generated project recommendations are pending.
- AI-generated interview questions are pending.
- Structured AI response validation is pending.
- AI cost management is pending.

### Database

- Resume analysis model is pending.
- Persistent analysis history is pending.
- User-to-analysis relationships are pending.
- Analysis ownership checks are pending.
- Database migrations are not implemented.
- Automated TiDB-specific integration tests are pending.

### Authentication

- Email verification is not implemented.
- Password reset is not implemented.
- Server-side session revocation is not implemented.
- Actual session expiration timing remains untested.
- Duplicate registration responses can reveal
  whether an account exists.

### Security

- Production HTTPS is pending.
- Secure cookies must be enabled for HTTPS deployment.
- Flask debug mode must be disabled in production.
- Persistent rate-limit storage is pending.
- Rate limiting currently uses IP addresses only.
- Production proxy configuration requires review.
- Database outage behavior requires further review.
- Authenticated requests currently load the user
  before route processing, including logout.
- Production-safe testing configuration requires review.
- Temporary file cleanup warning requires investigation.

### Testing

- SQLite does not reproduce every TiDB behavior.
- 80 passing tests do not establish full code coverage.
- Load testing has not been performed.
- Browser automation testing is pending.
- Production deployment testing is pending.
- Full security assessment is pending.

### Accessibility

- Resume result progress indicator needs
  an accessible name.
- Additional keyboard navigation and viewport
  edge-case testing is pending.

---

## 33. Day 3 Backup Reconciliation

Day 3 implementation was previously committed
and pushed to GitHub.

Verified Day 3 commit:

    ed84a58

Commit message:

    Complete Day 3 Jinja2 frontend, responsive UI and integration tests

The developer previously confirmed:

- All 40 automated tests passed.
- All 15 final implementation checks passed.
- GitHub push succeeded.
- Local working tree was clean.

This entry reconciles the deferred Day 3 backup
status documentation.

---

## 34. Day 4 Git and GitHub Backup

### Repository

    https://github.com/SaiKarthikeya-Kataram/AI-Resume-Analyzer

### Branch

    main

### Planned Commit Message

    Complete Day 4 database authentication security and 80 automated tests

### Backup Checklist

- [ ] Day 4 documentation saved
- [ ] Testing mode disabled
- [ ] Final dependency verification completed
- [ ] Final secret verification completed
- [ ] .env excluded from Git
- [ ] .venv excluded from Git
- [ ] .env.example contains placeholders only
- [ ] Private resume files excluded
- [ ] Git changes reviewed
- [ ] Required project files staged
- [ ] Staged files reviewed
- [ ] Day 4 commit created
- [ ] GitHub push successful
- [ ] Remote repository verified
- [ ] Working tree clean

### Commit Hash

Pending Topic 22.

### Push Status

Pending Topic 22.

### Final Day 4 Status

Implementation and revision completed.

Documentation and GitHub backup are being finalized.

---

## 35. Day 4 Achievement Summary

- Learned database fundamentals.
- Learned SQL and CRUD operations.
- Learned ORM and SQLAlchemy.
- Connected Flask to TiDB Cloud.
- Implemented persistent user accounts.
- Implemented password hashing.
- Implemented registration and login.
- Implemented sessions and logout.
- Protected application routes.
- Personalized the application for authenticated users.
- Implemented authentication security.
- Created isolated database tests.
- Expanded automated tests from 40 to 80.
- Successfully passed all 80 automated tests.
- Achieved 97.09% Day 4 theory accuracy.
- Achieved 95.01% cumulative theory accuracy.

Day 4 has established the database and authentication
foundation required for the AI-powered features
planned for subsequent development days.

---

## 36. Next Day — Day 5: Resume Text Extraction

### Objective

Implement real resume document processing so
ResumeAI can extract text from uploaded resumes
and prepare it for AI analysis.

### Planned Topics

1. Introduction to document processing
2. PDF file structure fundamentals
3. DOCX file structure fundamentals
4. Python file handling revision
5. File upload processing in Flask
6. Installing pypdf
7. Installing python-docx
8. PDF text extraction
9. DOCX text extraction
10. Resume text input processing
11. Text cleaning and normalization
12. File content validation
13. Empty and corrupted document handling
14. Resume processing security
15. Flask resume extraction integration
16. Automated extraction testing
17. Day 5 revision
18. PROJECT_LOG.md update
19. Git commit and GitHub push

The Day 5 syllabus is provisional and may be
adjusted according to implementation requirements.

### Expected Day 5 Outcome

- Upload a valid PDF resume.
- Extract readable PDF text.
- Upload a valid DOCX resume.
- Extract readable DOCX text.
- Accept manually pasted resume text.
- Validate and normalize extracted text.
- Handle invalid documents safely.
- Prepare resume text for future AI analysis.
- Test the extraction workflow.

No real AI-generated resume evaluation is expected
until the OpenAI API integration is implemented.

---

# END OF DAY 4 DOCUMENTATION

---

---

# DAY 4 — FINAL COMPLETION RECORD

## Completion Information

- Completion Date: 30 December 2026
- Topics Completed: 22/22
- Day 4 Progress: 100%
- Implementation Status: Completed
- Documentation Status: Completed
- Revision Status: Completed
- GitHub Backup Status: Successful

This final record supersedes the pending documentation
and backup statuses in the earlier Day 4 sections.

## Final Topic Status

| Topic | Subject | Status |
|-------|---------|--------|
| 20 | Day 4 Revision | Completed |
| 21 | PROJECT_LOG.md Update | Completed |
| 22 | Git Commit and GitHub Push | Completed |

## Final Testing Results

- Existing regression tests: 50/50
- New authentication tests: 30/30
- Total automated tests: 80/80
- Failed tests: 0
- Test pass rate: 100%
- Security testing stages: 8/8
- Topic 19 implementation checks: 11/11
- Documentation checks: 8/8
- Pre-commit security checks: 8/8
- GitHub verification checks: 13/13

All results are based on successful local testing
and developer confirmation.

## Final Theory Performance

- Day 4 marks: 100/103
- Day 4 accuracy: 97.09%
- Cumulative marks: 362/381
- Cumulative accuracy: 95.01%

Skipped quizzes and retests are excluded.

## GitHub Backup

Repository:

https://github.com/SaiKarthikeya-Kataram/AI-Resume-Analyzer

Branch:

main

Day 4 implementation commit message:

Complete Day 4 database authentication security and 80 automated tests

Commit hash:

Not recorded in this learning log.

## Final Backup Verification

- [x] Day 4 implementation documentation saved
- [x] Testing mode disabled
- [x] Dependency verification completed
- [x] Secret verification completed
- [x] .env excluded from Git
- [x] .venv excluded from Git
- [x] .env.example contains placeholders only
- [x] Private resume files excluded
- [x] Git changes reviewed
- [x] Required files staged
- [x] Staged files reviewed
- [x] Day 4 implementation commit created
- [x] GitHub push successful
- [x] Remote repository verified by developer
- [x] Working tree clean after implementation push

## Final GitHub File Verification

- [x] Latest Day 4 implementation commit
- [x] database.py
- [x] models.py
- [x] security.py
- [x] sql_practice.py
- [x] password_practice.py
- [x] certs/isrgrootx1.pem
- [x] tests/test_auth.py
- [x] templates/security_error.html
- [x] PROJECT_LOG.md
- [x] Safe .env.example
- [x] Private files excluded
- [x] Clean local working tree

## Day 4 Final Achievement

ResumeAI now has a functional database-backed
authentication system with persistent user accounts,
password hashing, registration, login, sessions,
logout, protected routes and personalized pages.

Authentication security includes CSRF protection,
rate limiting, security response headers, input
validation and environment-based secret management.

The application has 80 passing automated tests,
including 30 dedicated database and authentication
tests using an isolated SQLite database.

The application is still under development and
is not production-ready.

Previously documented limitations remain pending.

## Next Development Stage

Day 5 — Resume Text Extraction

Status: Ready to Start

Focus:

- PDF text extraction
- DOCX text extraction
- Resume text processing
- File content validation
- Document error handling
- Flask integration
- Automated extraction testing

---

DAY 4 OFFICIALLY COMPLETED — 22/22 TOPICS

---


---

# DAY 5 — Resume Extraction and Document Processing

## 1. Daily Information

- Date: 31 December 2026
- Project: AI-Powered Resume Analyzer and Career Guidance Website
- Application Name: ResumeAI
- Developer: Sai Karthikeya Kataram
- Learning Approach: 40% Theory and 60% Implementation
- Start Time: 11:29 AM IST
- Status: Implementation, testing and revision completed
- Pending: Documentation verification and GitHub push

## 2. Objectives

- Understand document processing fundamentals.
- Understand PDF and DOCX file structures.
- Learn Python binary file handling.
- Process uploaded resumes using Flask.
- Extract readable text from PDF documents.
- Extract paragraphs and tables from DOCX documents.
- Process manually pasted resume text.
- Clean and normalize extracted text.
- Validate document formats and internal structures.
- Handle invalid, encrypted and corrupted documents.
- Implement document processing resource limits.
- Integrate the resume parser with Flask.
- Display actual extracted resume content.
- Perform automated and manual testing.

## 3. Topics Covered

1. Introduction to Document Processing
2. PDF File Structure and Types
3. DOCX File Structure
4. Python File Handling Revision
5. File Upload Processing in Flask
6. Installing and Understanding pypdf
7. Installing and Understanding python-docx
8. PDF Text Extraction
9. DOCX Text Extraction Including Tables
10. Manually Pasted Resume Text Processing
11. Text Cleaning and Normalization
12. File Type and Content Validation
13. Empty, Encrypted, Scanned and Corrupted Document Handling
14. Resume Processing Security and Resource Limits
15. Integrating Extraction with Flask Application
16. Automated Extraction and Regression Testing
17. Complete Day 5 Revision
18. Update PROJECT_LOG.md
19. Git Commit and GitHub Push

## 4. Document Processing Fundamentals

Learned:

- Document processing
- Structured and unstructured information
- Text extraction
- Document validation
- Text preprocessing
- Text normalization
- Document processing pipelines
- Difference between text extraction and AI analysis
- Importance of preparing clean input for LLMs

Document extraction does not necessarily require AI.

The current application uses Python libraries to extract
and preprocess resume content.

## 5. PDF File Structure

Learned:

- Portable Document Format
- PDF header
- PDF body
- Cross-reference information
- PDF trailer
- PDF file signature: %PDF-
- Digital PDFs
- Scanned PDFs
- Image-only PDFs
- Encrypted PDFs
- Optical Character Recognition (OCR)

pypdf extracts embedded readable text.

Image-only PDFs without a readable text layer require OCR,
which is not implemented in the current version.

## 6. DOCX File Structure

Learned:

- DOCX is a ZIP-based Office Open XML format.
- XML stores document structure and content.
- Paragraphs contain textual information.
- Runs represent portions of paragraph content.
- Tables contain rows and cells.
- DOC and DOCX are different file formats.

Important internal DOCX files:

- [Content_Types].xml
- _rels/.rels
- word/document.xml

DOCX extraction supports body paragraphs and tables.

Complex layouts, nested structures, headers, footers and
text boxes may require additional extraction support.

## 7. Python File Handling

Revised:

- open()
- read()
- write()
- seek()
- tell()
- close()
- Context managers
- Binary mode
- Text mode
- Bytes and strings
- BytesIO
- pathlib
- TemporaryDirectory
- Exception handling

Created:

file_handling_practice.py

Practical verification: 12/12 checks passed.

## 8. Flask File Upload Processing

Learned:

- HTTP POST requests
- multipart/form-data
- request.form
- request.files
- Werkzeug FileStorage
- File names and extensions
- MIME types
- File signatures
- Uploaded file streams
- Request size restrictions
- In-memory file processing

Created:

file_upload_practice.py

Used a separate local practice server on port 5001.

The practice server was used for development only.

Learned that file extensions and MIME types alone
cannot establish whether a document is valid.

## 9. Libraries Installed

Installed:

- pypdf
- python-docx

Additional dependencies installed automatically
were recorded in requirements.txt.

python-docx version observed: 1.2.0

Installation commands:

    python -m pip install pypdf
    python -m pip install python-docx

Dependency verification:

    python -m pip check

Updated dependency file:

    python -m pip freeze | Set-Content -Encoding ascii requirements.txt

Created:

- pypdf_practice.py
- docx_practice.py

## 10. PDF Text Extraction

Implemented:

- Reading PDF documents using PdfReader.
- Processing PDF bytes using BytesIO.
- Iterating through PDF pages.
- Extracting embedded text.
- Combining extracted text from multiple pages.
- Detecting encrypted PDFs.
- Rejecting empty and unreadable PDFs.
- Handling invalid PDF documents.

Created:

pdf_extraction_practice.py

Practice tests: 5/5 passed.

## 11. DOCX Text Extraction

Implemented:

- Reading DOCX files using Document.
- Extracting paragraphs.
- Extracting table rows and cells.
- Preserving body paragraph and table order.
- Skipping empty content.
- Handling invalid DOCX files.
- Rejecting ordinary ZIP files disguised as DOCX.

Used:

- Document
- Paragraph
- Table
- iter_inner_content()

Table cells are represented using pipe separators.

Example:

    Skill | Level
    Python | Beginner
    SQL | Beginner

Created:

docx_extraction_practice.py

Practice tests: 7/7 passed.

## 12. Manually Pasted Resume Text

Implemented:

- String input validation.
- Empty text rejection.
- Whitespace-only text rejection.
- Removal of surrounding whitespace.
- Preservation of meaningful internal content.
- Unicode text support.
- Invalid input type handling.

Created:

pasted_text_practice.py

Practice tests: 10/10 passed.

## 13. Text Cleaning and Normalization

Implemented:

- Unicode NFC normalization.
- Windows line-ending normalization.
- Carriage-return normalization.
- Non-breaking space conversion.
- Removal of selected invisible characters.
- Removal of unwanted control characters.
- Repeated whitespace reduction.
- Excessive blank-line reduction.
- Leading and trailing whitespace removal.
- Empty cleaned-text detection.

Preserved:

- Technical skill names
- Programming language symbols
- Email addresses
- URLs
- Numbers
- Meaningful punctuation
- Multilingual content

Examples of preserved skills:

- C++
- C#
- .NET
- Node.js
- Python

Created:

text_cleaning_practice.py

Practice tests: 21/21 passed.

## 14. File Type and Content Validation

Implemented:

- Filename validation.
- Case-insensitive extension validation.
- PDF signature validation.
- DOCX ZIP signature validation.
- Required DOCX archive entry validation.
- File content validation.
- Corrupted archive handling.
- Unsupported file format rejection.
- Empty file rejection.
- Mismatched document type rejection.

Allowed formats:

- .pdf
- .docx

Created:

file_validation_practice.py

Practice tests: 19/19 passed.

## 15. Document Error Handling

Created custom exception:

ResumeParserError

Implemented structured error messages and error codes.

Supported error codes include:

- PROCESSING_ERROR
- INVALID_INPUT
- INVALID_FILENAME
- UNSUPPORTED_FORMAT
- EMPTY_FILE
- EMPTY_TEXT
- INVALID_SIGNATURE
- INVALID_STRUCTURE
- CORRUPTED_DOCUMENT
- ENCRYPTED_DOCUMENT
- NO_READABLE_TEXT
- FILE_TOO_LARGE
- TOO_MANY_PAGES
- TEXT_TOO_LONG
- TOO_MANY_ARCHIVE_ENTRIES
- ARCHIVE_ENTRY_TOO_LARGE
- ARCHIVE_TOO_LARGE

Handled:

- Empty PDF documents
- Empty DOCX documents
- Blank documents
- Zero-page PDFs
- Image-only PDFs
- Encrypted PDFs
- Invalid PDF signatures
- Corrupted DOCX archives
- Invalid DOCX XML
- Legacy or potentially encrypted Word files
- Unsupported extensions

Created:

document_error_practice.py

Practice tests: 24/24 passed.

## 16. Resume Processing Security

Implemented resource limits:

| Security Control | Limit |
|------------------|-------|
| Total HTTP request size | 5 MiB |
| Individual resume file size | 5 MiB |
| Maximum PDF pages | 20 |
| Maximum resume characters | 50,000 |
| Maximum target role characters | 100 |
| Declared expanded DOCX size | 25 MiB |
| Maximum DOCX archive entries | 500 |
| Maximum declared individual DOCX entry size | 10 MiB |
| Resume processing rate limit | 10 requests/minute/account |

Additional protections:

- Authentication required.
- CSRF protection retained.
- Invalid file signatures rejected.
- Encrypted documents rejected.
- Duplicate DOCX archive entries rejected.
- Unsupported document types rejected.
- HTML escaping retained.
- Security headers retained.
- Sensitive resume content excluded from application logs.
- Resume content not permanently stored by this feature.

DOCX archive limits inspect declared ZIP metadata.

These controls reduce processing risks but do not provide
complete protection against malicious documents.

Created:

processing_security_practice.py

Practice tests: 22/22 passed.

## 17. Resume Parser Module

Created:

resume_parser.py

Purpose:

Separate document processing logic from Flask routes.

Implemented functions:

- validate_file_size()
- validate_text_length()
- validate_docx_archive()
- validate_resume_file()
- extract_pdf_text()
- extract_docx_text()
- process_pasted_text()
- clean_resume_text()
- process_uploaded_resume()
- process_pasted_resume()

Implemented custom exception:

- ResumeParserError

Benefits:

- Separation of concerns
- Code reusability
- Easier maintenance
- Independent testing
- Consistent error handling
- Improved application organization

## 18. Flask Integration

Updated:

app.py

Integrated resume processing with the /analyze route.

The application now accepts:

1. PDF resume upload
2. DOCX resume upload
3. Manually pasted resume text

Implemented:

- Target role validation.
- Consent validation.
- Resume input validation.
- Duplicate input rejection.
- Bounded uploaded file reading.
- Resume parser integration.
- Structured parser error handling.
- User-friendly validation messages.
- Safe filename display.
- Actual resume processing statistics.
- Resume submission rate limiting.
- Generic processing logs without resume content.

Existing authentication and protected routes were retained.

## 19. Frontend Integration

Updated:

- templates/index.html
- templates/results.html
- static/css/style.css

Implemented:

- Document processing mode indicator.
- Resume upload interface.
- Manual resume text input.
- Target role input.
- Consent checkbox.
- Resume privacy notice.
- Processing success message.
- Extracted resume text display.
- Actual character count.
- Actual word count.
- Actual non-empty line count.
- Submission details.
- Responsive processing results.
- Process Another Resume button.
- Back to Overview button.

Removed outdated demo analysis results.

The interface explicitly states that AI analysis
has not yet been performed.

## 20. Resume Processing Pipeline

User Authentication
        |
        v
Resume Input + Target Role + Consent
        |
        v
Flask Request Validation
        |
        v
PDF / DOCX / Pasted Text
        |
        v
File and Resource Validation
        |
        v
Text Extraction
        |
        v
Text Cleaning and Normalization
        |
        v
Processing Statistics
        |
        v
Resume Processing Results

Future extension:

Cleaned Resume Text
        |
        v
LLM API Integration
        |
        v
Structured AI Analysis
        |
        v
Career Guidance and Recommendations

## 21. Synthetic Integration Documents

Created:

integration_practice.py

Generated synthetic test documents inside:

private_resumes/

Test documents include:

- sample_resume.pdf
- sample_resume.docx
- blank_resume.pdf
- blank_resume.docx
- encrypted_resume.pdf
- image_only_resume.pdf
- corrupted_resume.pdf
- corrupted_resume.docx
- fake_resume.pdf
- empty_resume.pdf
- too_many_pages.pdf
- unsupported_resume.txt

The private_resumes directory is excluded from Git.

Real personal resumes must not be committed to GitHub.

## 22. Manual Integration Testing

Verified:

- Valid PDF processing.
- Valid DOCX processing.
- Valid pasted text processing.
- Blank document rejection.
- Encrypted document rejection.
- Image-only PDF rejection.
- Corrupted document rejection.
- Invalid file signature rejection.
- Unsupported file rejection.
- Empty file rejection.
- PDF page limit.
- Missing target role.
- Missing consent.
- Missing resume input.
- Duplicate resume input.
- Text normalization.
- HTML escaping.
- Responsive results.
- Protected routes.
- Logout functionality.
- Resume submission rate limiting.

Manual integration tests: 23/23 passed.

Result confirmed by developer.

## 23. Automated Testing

Updated:

tests/test_app.py

Created:

tests/test_resume_parser.py

Retained:

tests/test_auth.py

Implemented automated coverage for:

- PDF extraction
- DOCX extraction
- DOCX tables
- Text normalization
- Unicode handling
- Document validation
- Invalid document handling
- Resource limits
- Flask integration
- Authentication
- Protected routes
- HTML escaping
- Security headers
- Rate limiting
- Account-based rate-limit isolation
- Processing statistics
- AI analysis pending notice

Used synthetic documents rather than real resumes.

Used isolated SQLite testing mode to avoid modifying
production TiDB user records.

## 24. Testing Problems and Solutions

### Problem 1: Outdated Results Assertions

Old tests expected:

- Resume Analysis Results
- Identified Skills
- Missing Skills
- Demo Results

Solution:

Updated assertions to match actual document processing
results and pending AI analysis features.

### Problem 2: Invalid PDF and DOCX Test Files

Old tests submitted arbitrary bytes as document files.

The new parser correctly rejected these files.

Solution:

Replaced fake successful-upload fixtures with genuine
synthetic PDF and DOCX documents.

### Problem 3: HTTP 429 During Automated Tests

Independent tests shared rate-limit counters.

Solution:

Reset rate-limit counters using setUp() and tearDown().

Retained dedicated tests for actual rate-limit enforcement.

### Problem 4: Simulated Internal Server Error

The test suite intentionally generated a RuntimeError.

This was expected behavior used to verify HTTP 500 handling.

No correction was required for the simulated error.

### Problem 5: Temporary File ResourceWarning

An earlier oversized multipart request test produced
an unclosed temporary file warning.

The oversized request test was revised to avoid
unnecessary multipart temporary files.

ResourceWarning diagnostics were executed and reviewed.

The original multipart resource leak has not been
independently confirmed as resolved.

Further investigation remains pending if the warning recurs.

## 25. Automated Test Results

Initial application regression test:

- Test methods executed: 50
- Passed test methods: 41
- Failed test methods: 9
- Recorded assertion failures: 11

After updating the test suite:

- Application integration tests: Passed
- Resume parser unit tests: Passed
- Authentication tests: Passed
- Complete combined test suite: Passed
- Python compilation: Passed
- Dependency compatibility: Passed

The developer confirmed successful execution of the
complete automated test suite.

Exact final automated test count was not supplied.

## 26. Practice Test Results

| Practice Program | Result |
|------------------|--------|
| PDF Extraction | 5/5 |
| DOCX Extraction | 7/7 |
| Pasted Resume Processing | 10/10 |
| Text Cleaning | 21/21 |
| File Validation | 19/19 |
| Document Error Handling | 24/24 |
| Processing Security | 22/22 |
| Total | 108/108 |

All practice tests passed.

Additional earlier file handling and installation
verification checks were completed separately.

## 27. Final Website Verification

Verified:

1. Existing test account login.
2. Successful PDF resume processing.
3. Successful DOCX resume processing.
4. Successful pasted resume processing.
5. Actual processing statistics.
6. Fake PDF rejection.
7. AI analysis pending notice.
8. Successful logout.

Final website checks: 8/8 passed.

## 28. Theory Quiz Performance

| Topic | Score |
|-------|-------|
| Introduction to Document Processing | 9/10 |
| PDF File Structure | 10/10 |
| DOCX File Structure | 10/10 |
| Python File Handling | 10/10 |
| Flask File Upload Processing | 10/10 |
| Total | 49/50 |

Day 5 Theory Accuracy: 98.00%

Implementation topics were verified through practical
tasks rather than additional quizzes.

## 29. Overall Learning Performance

| Day | Score | Accuracy |
|-----|-------|----------|
| Day 1 | 69/75 | 92.00% |
| Day 2 | 78/86 | 90.70% |
| Day 3 | 115/117 | 98.29% |
| Day 4 | 100/103 | 97.09% |
| Day 5 | 49/50 | 98.00% |
| Total | 411/431 | 95.36% |

Scores represent recorded theory assessments.

Practical testing results are tracked separately.

## 30. Files Created

- resume_parser.py
- file_handling_practice.py
- file_upload_practice.py
- pypdf_practice.py
- docx_practice.py
- pdf_extraction_practice.py
- docx_extraction_practice.py
- pasted_text_practice.py
- text_cleaning_practice.py
- file_validation_practice.py
- document_error_practice.py
- processing_security_practice.py
- integration_practice.py
- tests/test_resume_parser.py

## 31. Files Updated

- app.py
- requirements.txt
- templates/index.html
- templates/results.html
- static/css/style.css
- tests/test_app.py
- PROJECT_LOG.md

Existing authentication, database and security modules
were retained.

## 32. Important Commands

Activate virtual environment:

    .\.venv\Scripts\Activate.ps1

Verify dependencies:

    python -m pip check

Generate synthetic integration documents:

    python integration_practice.py

Verify TiDB connection:

    python database.py

Enable isolated testing mode:

    $env:RESUMEAI_TESTING = "1"

Run automated tests:

    python -m unittest discover -s tests -v

Disable isolated testing mode:

    Remove-Item Env:RESUMEAI_TESTING

Run the application:

    python app.py

Application URL:

    http://127.0.0.1:5000

## 33. Interview Preparation

Q1. How does ResumeAI extract PDF text?

Using pypdf to extract embedded text from PDF pages.

Q2. How does ResumeAI process DOCX documents?

Using python-docx to extract body paragraphs and tables.

Q3. Why use BytesIO?

To process binary data using an in-memory file-like object.

Q4. Why is OCR required for scanned PDFs?

Image-only documents do not contain directly extractable
text unless a readable text layer is available.

Q5. Why validate file signatures?

Extensions can be renamed and do not prove file identity.

Q6. Why clean extracted resume text?

To create consistent input while preserving meaningful
resume information.

Q7. Why separate the resume parser from Flask?

For maintainability, reusability and independent testing.

Q8. What is a custom exception?

An application-defined exception used to represent
specific processing errors.

Q9. What is regression testing?

Checking that new changes do not break existing features.

Q10. What is test isolation?

Preventing one test from affecting another test.

Q11. How does ResumeAI protect uploaded documents?

Using authentication, consent, format validation,
resource limits and restricted request processing.

Q12. Does ResumeAI currently perform AI analysis?

No. Document extraction and preprocessing are implemented.
LLM integration is scheduled for the next development phase.

## 34. Current Limitations

- OCR is not implemented.
- AI analysis is not implemented.
- Actual resume match scoring is not implemented.
- Skill gap recommendations are not implemented.
- Career roadmap generation is not implemented.
- Interview question generation is not implemented.
- Permanent resume analysis history is not implemented.
- Complex document layouts may not extract perfectly.
- DOCX archive checks rely partly on declared metadata.
- Hard document processing timeouts are not implemented.
- Production-grade malware scanning is not implemented.
- Isolated document processing workers are not implemented.
- Rate-limit storage is currently in memory.
- Production HTTPS configuration remains pending.
- Original multipart ResourceWarning resolution is unverified.
- Automated SQLite tests do not replace TiDB integration tests.

## 35. Day 5 Achievements

- Learned document processing fundamentals.
- Learned PDF and DOCX internal structures.
- Implemented PDF text extraction.
- Implemented DOCX paragraph and table extraction.
- Implemented pasted resume processing.
- Built a reusable resume parser.
- Implemented text cleaning and normalization.
- Implemented document validation.
- Implemented structured error handling.
- Implemented processing resource limits.
- Integrated resume processing with Flask.
- Replaced demo results with actual extracted content.
- Preserved authentication and security functionality.
- Completed 108 parser practice tests.
- Completed 23 manual integration tests.
- Passed the updated automated test suite.
- Completed 8 final website verification checks.
- Completed Day 5 revision.
- Achieved 98.00% theory accuracy.

## 36. GitHub Status

Repository:

https://github.com/SaiKarthikeya-Kataram/AI-Resume-Analyzer

Branch: main

Planned commit message:

Complete Day 5 resume extraction processing and automated tests

Commit status: Pending Topic 19

GitHub push status: Pending Topic 19

Final working tree verification: Pending Topic 19

## 37. Next Day Plan

DAY 6 — LLM API Integration

Planned topics:

- Introduction to Artificial Intelligence APIs
- Large Language Models
- API fundamentals
- HTTP requests and responses
- JSON data structures
- API keys
- Environment variable security
- OpenAI API integration
- Prompt engineering
- Structured model outputs
- Token usage and API costs
- API error handling
- Timeouts and rate limits
- Resume data privacy
- Consent before external AI processing
- Testing LLM integration

Goal:

Connect the resume processing pipeline to an LLM API
securely and prepare the application for actual AI-powered
resume analysis.

## 38. Day 5 Completion Status

- Topics 1-17: Completed
- Topic 18: Documentation prepared
- Topic 19: Pending
- Theory accuracy: 98.00%
- Overall theory accuracy: 95.36%
- Parser practice tests: 108/108 passed
- Manual integration tests: 23/23 passed
- Final website verification: 8/8 passed
- Complete automated test suite: Passed

Day 5 will be officially completed after documentation
verification, Git commit and successful GitHub push.

---

## 39. Final GitHub Verification

- Branch: main
- Implementation commit: 6407cec
- Full commit hash: 6407cec418c076a4166581fa78630a2fe38f2044
- Commit message: Complete Day 5 resume extraction processing and automated tests
- Git push: Successful
- Local and remote-tracking commit hashes: Matching
- Working tree: Clean at verification

## 40. Final Day 5 Completion Report

- Date: 31 December 2026
- Topics completed: 19/19
- Completion percentage: 100%
- Theory score: 49/50
- Theory accuracy: 98.00%
- Overall theory score: 411/431
- Overall theory accuracy: 95.36%
- Parser practice tests: 108/108 passed
- Manual integration tests: 23/23 passed
- Final website verification: 8/8 passed
- Complete automated test suite: Passed
- Documentation: Completed
- Implementation commit: Completed
- Implementation GitHub push: Completed

Day 5 implementation and learning objectives completed.

Next: Day 6 — LLM API Integration.

---
---

# DAY 6 — LOCAL LLM INTEGRATION, AI ENGINEERING AND AUTOMATED TESTING

## 1. Learning Information

- Learning Date: 01 January 2027
- Documentation Date: 02 January 2027
- Project: AI-Powered Resume Analyzer & Career Guidance Website
- Application Name: ResumeAI
- Developer: Sai Karthikeya Kataram
- Target Role: AI Engineer
- Learning Day: 6
- Total Topics: 26
- Learning Approach: Theory and practical implementation
- Documentation Status: Prepared
- Git Commit and Push: Pending

## 2. Day 6 Objectives

- Understand Artificial Intelligence and Large Language Models.
- Understand Transformer architecture, tokens and context windows.
- Learn API communication using HTTP and JSON.
- Configure a free local AI inference environment.
- Integrate Ollama and Qwen3 with Python.
- Implement prompt engineering.
- Generate and validate structured AI responses.
- Build a reusable AI service.
- Implement performance optimization.
- Handle AI errors, timeouts and retries.
- Implement AI security and privacy protections.
- Integrate local AI with the Flask application.
- Perform automated and real-model integration testing.
- Resolve testing and database resource cleanup issues.

## 3. Day 6 Topic Completion

| No. | Topic | Status |
|---|---|---|
| 01 | AI, ML, DL and Generative AI | Completed |
| 02 | Large Language Models | Completed |
| 03 | Transformer Architecture | Completed |
| 04 | Tokens and Context Windows | Completed |
| 05 | AI APIs | Completed |
| 06 | HTTP Requests and Responses | Completed |
| 07 | JSON Data Format | Completed |
| 08 | API Keys and Authentication | Completed |
| 09 | Ollama and Qwen3 Installation | Completed |
| 10 | Ollama Python SDK | Completed |
| 11 | First Local LLM API Request | Completed |
| 12 | Prompt Engineering | Completed |
| 13 | System Instructions and User Input | Completed |
| 14 | Model Parameters | Completed |
| 15 | Structured AI Outputs | Completed |
| 16 | Reusable Local AI Service | Completed |
| 17 | Token Usage and Performance Optimization | Completed |
| 18 | AI API Error Handling | Completed |
| 19 | Timeouts and Retries | Completed |
| 20 | Prompt Injection and Hallucinations | Completed |
| 21 | Resume Privacy and User Consent | Completed |
| 22 | Ollama and Flask Integration | Completed |
| 23 | Automated AI Integration Testing | Completed |
| 24 | Day 6 Revision | Completed |
| 25 | PROJECT_LOG.md Documentation | Prepared |
| 26 | Git Commit and GitHub Push | Pending |

## 4. Artificial Intelligence Fundamentals

Learned the relationship between:

- Artificial Intelligence
- Machine Learning
- Deep Learning
- Generative AI
- Large Language Models

Understood that ResumeAI uses a pretrained generative language model rather than training a new AI model from scratch.

The application uses an LLM to understand resume content, identify existing skills and generate career recommendations.

## 5. Large Language Models

Learned the following concepts:

- Pretrained language models
- Natural language understanding
- Text generation
- Model parameters
- Inference
- Training versus inference
- Local versus cloud-based inference
- Model hallucinations

Selected a pretrained local language model suitable for the available hardware and project budget.

## 6. Transformer Architecture

Studied the important components of Transformer-based language models:

- Tokenization
- Token embeddings
- Positional information
- Self-attention
- Multi-head attention
- Feed-forward neural networks
- Causal masking
- Encoder and decoder architectures

Understood that causal masking prevents an autoregressive model from attending to future tokens during prediction.

No custom Transformer model was trained or implemented as part of Day 6.

## 7. Tokens and Context Windows

Learned that language models process tokens rather than directly processing words.

Understood:

- Input tokens
- Output tokens
- Context windows
- Token limits
- Token estimation
- Context budget management
- Response truncation

Configured a 4096-token context window for the local model.

Implemented approximate token estimation and context budget checks before submitting AI requests.

## 8. API Fundamentals

Learned how Application Programming Interfaces enable communication between software components.

Implemented practical exercises covering:

- API requests
- API responses
- Request parameters
- Response data
- API authentication
- Local API communication
- Simulated API responses

Practice file:

`api_practice.py`

Practical verification: 6/6 checks passed.

## 9. HTTP Communication

Learned:

- GET requests
- POST requests
- HTTP headers
- Request bodies
- Response bodies
- HTTP status codes
- Request timeouts

Created a local practice HTTP server and Python client.

Files:

- `http_server_practice.py`
- `http_client_practice.py`

Verified successful requests, invalid requests and unavailable routes.

Practical verification: 10/10 checks passed.

## 10. JSON Data Format

Learned:

- JSON objects
- JSON arrays
- Strings and numbers
- Boolean values
- Nested data
- Serialization
- Deserialization
- Invalid JSON handling

Used Python's JSON module to convert dictionaries into JSON and JSON responses into Python objects.

Practice file:

`json_practice.py`

Practical verification: 8/8 checks passed.

## 11. API Authentication

Learned:

- API keys
- Bearer authentication
- Authorization headers
- Environment variables
- Secret management
- API credential validation

Created a simulated API authentication exercise without exposing real credentials.

Practice file:

`api_auth_practice.py`

Practical verification: 9/9 checks passed.

The final local Ollama integration does not require an external AI API key.

## 12. AI Provider Selection

Original planned provider: OpenAI API.

Final Day 6 provider: Ollama with Qwen3.

Reasons for selecting local inference:

- Zero paid AI API budget.
- No per-request AI API charges.
- Local resume processing.
- Greater control over inference configuration.
- Compatibility with the available laptop hardware.
- Practical experience integrating a locally hosted LLM.

Removed unused OpenAI API configuration from the active project environment.

This decision avoids external AI API charges but does not eliminate electricity, hardware, internet or potential deployment costs.

## 13. Hardware Environment

Laptop: Dell G15 5511

Specifications:

- Processor: Intel Core i7-11800H
- RAM: 16 GB DDR4
- Memory Speed: 3200 MT/s
- GPU: NVIDIA GeForce RTX 3050 Laptop GPU
- GPU VRAM: 4 GB
- Usable Storage Capacity: Approximately 477 GB
- Operating System: Windows
- Development Environment: Visual Studio Code
- Terminal: Windows PowerShell
- Python Environment: Project virtual environment

Successfully executed a quantized local language model on the available hardware.

## 14. Ollama Installation

Installed Ollama using the Windows installer.

Verified installation using:

```powershell
ollama --version
```

Reported Ollama version:

```text
0.40.26
```

Verified the executable installation path:

```powershell
Test-Path "$env:LOCALAPPDATA\Programs\Ollama\ollama.exe"
```

Result:

```text
True
```

Resolved the initial PATH configuration issue and successfully accessed Ollama from PowerShell.

## 15. Qwen3 Model Installation

Downloaded the model using:

```powershell
ollama pull qwen3:4b
```

Verified the installed model using:

```powershell
ollama list
```

Executed the model using:

```powershell
ollama run qwen3:4b
```

Model information:

| Property | Value |
|---|---|
| Model | Qwen3 |
| Model Identifier | qwen3:4b |
| Parameter Count | Approximately 4 billion |
| Quantization | Q4_K_M |
| Download Size | Approximately 2.5 GB |
| Model Format | GGUF |
| AI Provider | Ollama |
| Configured Context | 4096 tokens |
| Inference Location | Local laptop |
| AI API Charges | ₹0 per request |

Successfully generated a real AI response through the Ollama interactive terminal.

## 16. Ollama Troubleshooting

### Issue 1: Ollama Command Not Recognized

Problem:

PowerShell could not locate the Ollama executable.

Resolution:

- Verified the installation directory.
- Updated the terminal PATH.
- Restarted the terminal.
- Verified the Ollama version.

### Issue 2: Model Runner Startup Failure

Problem:

```text
500 Internal Server Error:
llama-server process not started
```

Troubleshooting included:

- Reviewing Ollama server logs.
- Checking available hardware resources.
- Checking model runner configuration.
- Testing Flash Attention configuration.
- Checking the existing Ollama server.

The model subsequently started successfully.

The exact root cause of the initial runner failure was not conclusively established.

### Issue 3: Port Already in Use

Problem:

Port 11434 was already occupied when attempting to start another Ollama server.

Resolution:

Used the existing Ollama service instead of unnecessarily starting another server instance.

### Final Runtime Verification

Executed:

```powershell
ollama ps
```

Observed runtime configuration:

- Model: qwen3:4b
- Runtime allocation: Approximately 3.5 GB
- Processor allocation: 34% CPU / 66% GPU
- Context: 4096
- Runner: llamacpp

These percentages describe the reported model processor allocation, not live CPU or GPU utilization.

## 17. Local AI API Verification

Verified the local Ollama API using:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:11434/api/tags" |
    ConvertTo-Json -Depth 5
```

Successfully retrieved installed model information.

Local API address:

```text
http://127.0.0.1:11434
```

The application restricts its AI connection to the configured localhost endpoint.

## 18. Python Dependencies

Installed and used additional Python packages:

- requests
- ollama
- pydantic

Updated the dependency record using:

```powershell
python -m pip freeze | Set-Content -Encoding ascii requirements.txt
```

Verified dependency compatibility using:

```powershell
python -m pip check
```

The project continues to use its existing Flask, SQLAlchemy, PyMySQL, pypdf and python-docx dependencies.

## 19. Environment Configuration

Added the following local AI configuration to `.env` and `.env.example`:

```dotenv
AI_PROVIDER=ollama
OLLAMA_BASE_URL=http://127.0.0.1:11434
OLLAMA_MODEL=qwen3:4b
OLLAMA_TIMEOUT=180
OLLAMA_CONTEXT_LENGTH=4096
OLLAMA_TEMPERATURE=0.2
OLLAMA_TOP_P=0.9
OLLAMA_TOP_K=40
OLLAMA_MAX_OUTPUT_TOKENS=500
OLLAMA_SEED=42
```

Preserved existing database and application security configuration.

Verified that `.env` remains ignored by Git and `.env.example` can be tracked.

No database passwords, application secrets or private credentials are included in this documentation.

## 20. Ollama Python SDK

Created:

`ollama_sdk_practice.py`

Implemented:

- Loading environment configuration.
- Creating an Ollama client.
- Listing available models.
- Retrieving model information.
- Checking running models.
- Verifying API connectivity.

Practical verification: 10/10 checks passed.

## 21. First Local LLM API Request

Created:

`llm_request_practice.py`

Implemented:

- System messages.
- User messages.
- Local model requests.
- Non-streaming responses.
- Model parameter configuration.
- Response metadata extraction.
- Input and output token tracking.

Successfully submitted a synthetic resume to the local AI model and received a real response.

Practical verification: 10/10 checks passed.

## 22. Prompt Engineering

Created:

`prompt_practice.py`

Compared basic prompts with structured, task-specific prompts.

Learned the importance of:

- Clear instructions.
- Task context.
- Explicit output requirements.
- Relevant input data.
- Restrictions against invented qualifications.
- Consistent response structure.

Practical verification: 10/10 checks passed.

## 23. System Instructions and User Messages

Created:

`message_roles_practice.py`

Implemented separate system and user messages.

System instructions define:

- AI behavior.
- Analysis requirements.
- Security restrictions.
- Output expectations.

User messages provide:

- Resume content.
- Target job role.

Resume content is treated as untrusted input rather than trusted instructions.

Practical verification: 11/11 checks passed.

## 24. Model Parameter Configuration

Created:

`model_parameters_practice.py`

Experimented with different temperature settings and learned how model parameters influence response generation.

| Parameter | Configured Value |
|---|---|
| Temperature | 0.2 |
| Top P | 0.9 |
| Top K | 40 |
| Context Length | 4096 |
| Maximum Output Tokens | 500 |
| Seed | 42 |
| Client Timeout | 180 seconds |
| Thinking Mode | Disabled for analysis requests |

Selected relatively low randomness to improve consistency for resume analysis.

These parameters improve control but do not guarantee deterministic or factually correct responses.

Practical verification: 11/11 checks passed.

## 25. Structured AI Outputs

Created:

`structured_output_practice.py`

Implemented structured JSON responses using Pydantic.

The initial analysis schema contains:

```json
{
    "target_role": "AI Engineer",
    "identified_skills": [
        "Python",
        "Flask",
        "SQL",
        "Git"
    ],
    "skill_gaps": [
        "Machine Learning",
        "TensorFlow",
        "PyTorch"
    ],
    "career_recommendation": "Build practical machine learning projects."
}
```

Implemented validation for:

- Required fields.
- Expected data types.
- Invalid JSON.
- Unexpected fields.
- Skill list restrictions.
- Invalid structured responses.

Actual practice inference results:

| Metric | Result |
|---|---|
| Input Tokens | 151 |
| Output Tokens | 87 |
| Total Tokens | 238 |
| Response Time | 4.20 seconds |
| Effective Output Speed | 20.71 tokens/second |
| AI API Charges | ₹0 |

All six structured-output practice stages passed.

## 26. Reusable AI Service

Created:

- `ai_service.py`
- `ai_service_practice.py`

Implemented a reusable AI analysis service with:

- Environment configuration.
- Local Ollama client creation.
- Resume input validation.
- Target role validation.
- Prompt construction.
- Structured response schemas.
- AI response validation.
- Performance metadata.
- Custom AI exceptions.

Implemented the reusable analysis function:

```python
analyze_resume(resume_text, target_role)
```

Configured the AI input limits:

- Maximum target role length: 100 characters.
- Maximum resume input length: 6000 characters.
- Maximum identified skills: 50.
- Maximum recommended skill gaps: 3.

Validated target role consistency, duplicate skills and overlapping identified and recommended skills.

Practical verification:

- 16/16 practical checks passed.
- 8/8 AI service practice stages passed.

## 27. AI Performance Optimization

Created:

- `ai_optimizer.py`
- `ai_performance_practice.py`

Implemented:

- Resume text whitespace optimization.
- Approximate token estimation.
- Context budget calculation.
- Reserved output token capacity.
- Safety token allowance.
- Oversized context rejection.
- Model keep-alive.
- Effective output speed calculation.
- Token usage reporting.

The model is configured to remain loaded for a limited period after requests to reduce repeated model-loading overhead.

Token estimates are approximate and do not replace the model's actual tokenizer.

Practical verification:

- 18/18 practical checks passed.
- 8/8 optimization practice stages passed.

## 28. AI Error Handling

Created:

`ai_error_practice.py`

Extended the reusable AI service with safe error handling.

Implemented handling for:

- Invalid resume input.
- Invalid target roles.
- Unavailable AI service.
- Invalid model responses.
- Malformed JSON.
- Response validation failures.
- Context limit violations.
- AI request failures.

Custom exception:

`AIServiceError`

Implemented application-friendly error codes and HTTP status mappings.

Avoided intentionally exposing raw internal exception details to website users.

Practical verification:

- 18/18 practical checks passed.
- 18/18 AI error-handling tests passed.

## 29. Timeouts and Retries

Created:

- `ai_retry.py`
- `ai_retry_practice.py`

Implemented:

- Configurable client timeout.
- Controlled request retries.
- Retryable error handling.
- Non-retryable error handling.
- Request attempt tracking.
- Retry count tracking.
- Safe failure reporting.

Integrated the retry mechanism into the reusable AI service.

The configured client timeout is not necessarily a strict end-to-end request deadline when retries are involved.

Practical verification:

- 19/19 practical checks passed.
- 14/14 timeout and retry tests passed.

## 30. Prompt Injection Protection

Created:

- `ai_guardrails.py`
- `ai_security_practice.py`

Implemented suspicious input detection covering patterns such as:

- Ignoring previous instructions.
- Revealing system prompts.
- Overriding application instructions.
- Inventing qualifications.
- Changing the intended analysis role.

Implemented text normalization to improve detection of suspicious input patterns.

Suspicious requests can be rejected before being submitted to the model.

These protections are heuristic and cannot guarantee prevention of every prompt injection technique.

## 31. Hallucination Reduction

Implemented:

- Resume skill evidence verification.
- Detection of unsupported identified skills.
- Duplicate skill rejection.
- Detection of recommended skills already present in the resume.
- Structured output validation.
- Target role consistency checks.

The model is instructed not to invent qualifications, experience or skills.

Important limitation:

A skill appearing in a resume does not independently prove that the candidate possesses professional proficiency in that skill.

AI security verification:

- 20/20 practical checks passed.
- 17/17 AI security tests passed.

## 32. Resume Privacy and User Consent

Created:

- `resume_privacy.py`
- `private_ai_service.py`
- `privacy_practice.py`

Implemented:

- Explicit user consent validation.
- Recognized personal information redaction.
- Email masking.
- Supported phone number masking.
- Labelled personal field masking.
- Privacy metadata.
- Privacy-aware AI analysis.
- Safe privacy event logging.

Implemented the privacy-aware service:

```python
analyze_resume_privately(
    resume_text,
    target_role,
    consent=False
)
```

The Flask application uses this service before submitting resume content to the local model.

Recognized personal information is filtered before AI inference.

Privacy limitations:

- Redaction is pattern-based.
- Unlabelled names and some addresses may not be detected.
- International phone formats may require additional rules.
- Original resume text exists temporarily in application memory.
- Local AI inference does not mean every application component is local, because authentication uses TiDB Cloud.
- Complete anonymization is not guaranteed.

Practical verification:

- 20/20 practical checks passed.
- 17/17 privacy tests passed.

## 33. Flask and Ollama Integration

Updated:

- `app.py`
- `templates/index.html`
- `templates/results.html`
- `static/css/style.css`

Integrated the privacy-aware AI service into the Flask resume analysis route.

The application now supports:

- PDF resume analysis.
- DOCX resume analysis.
- Pasted resume text analysis.
- Target job role selection.
- User consent.
- Real local AI inference.
- Identified skills.
- Recommended skills.
- Basic career recommendations.
- AI performance metrics.
- Privacy and security information.
- User-friendly AI error messages.

Successfully replaced the previous resume-processing-only workflow with a functional AI-powered analysis workflow.

All 11 final Flask integration practical checks passed.

## 34. Complete Application Workflow

1. User registers or logs into ResumeAI.
2. User enters the target job role.
3. User uploads a PDF or DOCX resume or pastes resume text.
4. User provides consent for AI processing.
5. Flask validates the submitted input.
6. Resume parser extracts and cleans readable text.
7. Privacy service validates consent and screens suspicious input.
8. Recognized personal information is redacted.
9. AI service optimizes the resume text.
10. Context budget is validated.
11. System and user messages are constructed.
12. Ollama receives the local AI request.
13. Qwen3 generates structured JSON.
14. Pydantic validates the response.
15. Skill evidence and recommendation checks are performed.
16. Performance and privacy metadata are prepared.
17. Flask renders the analysis results dashboard.

Permanent analysis history is not implemented at this stage.

## 35. Real Website AI Analysis Results

Successfully tested the integrated application using a synthetic resume.

Target role:

AI Engineer

Identified skills:

- Python
- Flask
- SQL
- Git

Recommended skills:

- TensorFlow
- PyTorch
- Machine Learning

Generated career recommendation:

Learn TensorFlow and PyTorch to build scalable AI models.

Actual recorded inference metrics:

| Metric | Result |
|---|---|
| Provider | Ollama |
| Model | qwen3:4b |
| Response Time | 11.58 seconds |
| Input Tokens | 326 |
| Output Tokens | 83 |
| Total Tokens | 409 |
| Effective Output Speed | 7.16 tokens/second |
| Request Attempts | 1 |
| Retries | 0 |
| AI API Charges | ₹0 |
| Resume Source | Pasted text |
| Resume Characters | 283 |
| Word Count | 34 |
| Non-empty Lines | 13 |
| Personal Information Redactions | 3 |
| Consent | Provided |
| Privacy Filter | Applied |
| Input Pattern Check | Passed |
| Skill Evidence Check | Passed |
| Permanent Analysis Storage | Not implemented |

These metrics represent one observed analysis and are not guaranteed performance benchmarks.

## 36. AI Practice and Regression Testing

Verified the following practice suites:

| Practice Suite | Passed |
|---|---:|
| Reusable AI Service | 8/8 |
| AI Performance Optimization | 8/8 |
| AI Error Handling | 18/18 |
| Timeouts and Retries | 14/14 |
| AI Security | 17/17 |
| Resume Privacy | 17/17 |
| Total | 82/82 |

The practice suites included both mocked tests and real local AI requests.

These 82 practice stages are separate from the main automated unittest suite.

## 37. Automated AI Integration Testing

Created:

`tests/test_ai_integration.py`

Implemented 30 automated AI integration tests covering:

- Successful AI analysis.
- Results dashboard rendering.
- Identified skills.
- Recommended skills.
- Career recommendations.
- AI performance metadata.
- Privacy metadata.
- PDF and DOCX analysis.
- Invalid document rejection.
- Missing input rejection.
- Consent validation.
- Personal information protection.
- Prompt injection rejection.
- HTML escaping.
- AI service unavailability.
- AI request timeouts.
- Authentication requirements.
- Rate limiting.

Used mocked AI responses to avoid unnecessary model inference during automated application testing.

Result: 30/30 tests passed.

## 38. Existing Flask Test Updates

Updated:

`tests/test_app.py`

The existing tests required updates because the application changed from resume extraction to actual AI-powered analysis.

Updated:

- AI response mocking.
- Results page assertions.
- Resume extraction verification.
- Privacy-related assertions.
- AI completion notices.
- Storage status assertions.
- AI invocation checks.
- Security and rate-limiting tests.

Retained 73 Flask application test methods.

## 39. Testing Issues and Resolutions

### Issue 1: Outdated Test Assertions

Initial full test result:

```text
Ran 187 tests in 122.201s
FAILED (failures=17)
```

The existing Flask tests contained assertions designed for the previous resume-processing interface.

Resolution:

Updated the assertions to match the AI-powered application and mocked AI responses during application testing.

### Issue 2: Permanent Storage Assertion

The previous assertion searched for outdated storage wording.

Updated the test to verify:

```html
<dt>Permanent Analysis Storage</dt>
<dd>Not implemented</dd>
```

### Issue 3: Python Indentation Error

An incorrect indentation change caused an `IndentationError`.

A subsequent correction accidentally nested a test method, resulting in only 186 discovered tests.

Resolution:

Corrected the test method indentation and restored all 187 tests.

### Issue 4: Unclosed SQLite Database Connection

Observed:

```text
ResourceWarning: unclosed database
```

Inspected the authentication test database cleanup.

Updated:

`tests/test_auth.py`

Implemented explicit SQLAlchemy engine disposal:

```python
db.engine.dispose()
```

Retained:

- In-memory SQLite safety verification.
- Session removal.
- Temporary table cleanup.
- Authentication test isolation.

Also improved test response cleanup and cleanup registration.

The production TiDB configuration was not changed.

Latest resource verification reported no matching ResourceWarning messages.

## 40. Final Automated Testing Report

| Test Category | Passed |
|---|---:|
| Flask Application | 73/73 |
| AI Integration | 30/30 |
| Authentication | 30/30 |
| Resume Parser | 54/54 |
| Total | 187/187 |

Success rate: 100%.

Normal final execution:

```text
Ran 187 tests in 4.985s

OK
```

Final execution with resource tracing:

```text
Ran 187 tests in 9.649s

OK
```

Resource warning verification:

```powershell
Select-String -Path test_results.txt -Pattern "ResourceWarning:"
```

Result:

No matching output.

Expected invalid PDF diagnostic messages were observed during intentionally corrupted document tests.

These messages did not represent test failures.

## 41. Automated Testing Performance

| Metric | Before | After |
|---|---:|---:|
| Test Count | 187 | 187 |
| Execution Time | 122.201 seconds | 4.985 seconds |
| Reported Failures | 17 | 0 |

Observed execution time reduction: approximately 95.92%.

Observed testing speed improvement: approximately 24.51 times.

The improvement primarily resulted from mocking AI requests during application testing and correcting outdated tests.

This does not represent an equivalent improvement in real AI inference speed.

## 42. Important Testing Commands

Enable isolated testing mode:

```powershell
$env:RESUMEAI_TESTING = "1"
```

Verify Python syntax:

```powershell
python -m py_compile tests/test_app.py
python -m py_compile tests/test_auth.py
```

Run the complete automated test suite:

```powershell
python -m unittest discover -s tests -q
```

Run resource verification:

```powershell
python -X tracemalloc=5 -W always::ResourceWarning -m unittest discover -s tests -q 2>&1 |
    Tee-Object -FilePath test_results.txt
```

Search for resource warnings:

```powershell
Select-String -Path test_results.txt -Pattern "ResourceWarning:"
```

Remove testing mode:

```powershell
Remove-Item Env:RESUMEAI_TESTING -ErrorAction SilentlyContinue
```

## 43. Files Created During Day 6

### Practice Files

- api_practice.py
- http_server_practice.py
- http_client_practice.py
- json_practice.py
- api_auth_practice.py
- ollama_sdk_practice.py
- llm_request_practice.py
- prompt_practice.py
- message_roles_practice.py
- model_parameters_practice.py
- structured_output_practice.py
- ai_service_practice.py
- ai_performance_practice.py
- ai_error_practice.py
- ai_retry_practice.py
- ai_security_practice.py
- privacy_practice.py

### Application Modules

- ai_service.py
- ai_optimizer.py
- ai_retry.py
- ai_guardrails.py
- resume_privacy.py
- private_ai_service.py

### Automated Testing

- tests/test_ai_integration.py

## 44. Existing Files Updated During Day 6

- app.py
- templates/index.html
- templates/results.html
- static/css/style.css
- tests/test_app.py
- tests/test_auth.py
- requirements.txt
- .env
- .env.example
- PROJECT_LOG.md

The actual Git working-tree file list will be verified before committing.

## 45. Day 6 Learning Assessment

Theoretical quizzes completed before the learning approach was changed:

| Topic | Score |
|---|---:|
| AI Fundamentals | 10/10 |
| Large Language Models | 10/10 |
| Transformer Architecture | 14/15 |
| Total | 34/35 |

Day 6 assessed score: 97.14%.

Cumulative theoretical assessment:

| Day | Score |
|---|---:|
| Day 1 | 69/75 |
| Day 2 | 78/86 |
| Day 3 | 115/117 |
| Day 4 | 100/103 |
| Day 5 | 49/50 |
| Day 6 | 34/35 |
| Total | 445/466 |

Cumulative assessed accuracy: 95.49%.

The remaining Day 6 topics were verified through implementation and practical testing rather than quizzes.

No final Day 6 examination was conducted.

## 46. Updated Learning Approach

From Day 6 onward, the learning approach prioritizes:

- Important project-related concepts.
- Concise explanations.
- Understanding why each technology is required.
- Practical implementation.
- Complete code examples.
- Real application testing.
- Practical verification.

Theoretical quizzes and final examinations are discontinued according to the developer's learning preference.

## 47. Interview Preparation Knowledge

Important technical concepts gained during Day 6:

- Difference between Ollama and an LLM.
- Difference between local and cloud inference.
- Difference between model training and inference.
- Transformer architecture fundamentals.
- Token and context window management.
- API and SDK integration.
- HTTP and JSON communication.
- Prompt engineering.
- System and user messages.
- Model parameter configuration.
- Structured output generation.
- Pydantic validation.
- Reusable AI service architecture.
- AI error handling.
- Timeout and retry strategies.
- Prompt injection protection.
- Hallucination reduction.
- Privacy filtering and consent.
- Mocking AI responses.
- Automated integration testing.
- SQLAlchemy connection cleanup.

## 48. Current Project Feature Status

| Feature | Status |
|---|---|
| Responsive Dashboard | Completed |
| Flask Backend | Completed |
| TiDB Database Integration | Completed |
| User Registration | Completed |
| User Login and Logout | Completed |
| Password Hashing | Completed |
| Session Management | Completed |
| CSRF Protection | Implemented |
| Rate Limiting | Implemented |
| PDF Resume Extraction | Completed |
| DOCX Resume Extraction | Completed |
| Pasted Resume Processing | Completed |
| Resume Text Cleaning | Completed |
| Local LLM Integration | Completed |
| Structured AI Responses | Completed |
| Basic AI Skill Identification | Completed |
| Basic Skill Recommendations | Completed |
| Basic Career Recommendations | Completed |
| AI Error Handling | Implemented |
| AI Performance Tracking | Implemented |
| Prompt Injection Screening | Implemented |
| Resume Privacy Filtering | Implemented |
| User Consent | Implemented |
| Automated Testing | 187/187 Passed |
| Resume Match Score | Pending |
| Detailed Skill Gap Analysis | Pending |
| Personalized Career Roadmap | Pending |
| Project Recommendations | Pending |
| Interview Question Generation | Pending |
| Resume Improvement Suggestions | Pending |
| Permanent Analysis History | Pending |
| Production Deployment | Pending |

## 49. Current Limitations and Technical Debt

The application remains a development-stage project.

Known limitations:

- Local AI inference is synchronous.
- AI response time depends on hardware and input size.
- Token estimation is approximate.
- The 6000-character AI input limit is smaller than the parser's maximum text limit.
- Prompt injection detection is heuristic.
- Skill evidence checks cannot independently verify candidate proficiency.
- Personal information filtering does not guarantee complete anonymization.
- AI recommendations may contain inaccuracies.
- Automated application tests primarily use mocked AI responses.
- Real AI inference has been verified separately.
- Authentication tests use in-memory SQLite rather than a live TiDB database.
- Permanent analysis history is not implemented.
- Scanned PDF OCR is not implemented.
- Production-grade document processing isolation is pending.
- Production HTTPS and deployment configuration are pending.
- Production resource management requires further verification.
- Public hosting with local-model inference requires additional infrastructure planning.

Passing automated tests does not guarantee complete application security, production readiness or perfect AI accuracy.

## 50. Day 6 Major Achievement

Successfully transformed ResumeAI from a resume extraction and processing application into a functional AI-powered resume analysis application.

Integrated a real pretrained local LLM using Ollama and Qwen3.

Implemented structured AI responses, reusable AI services, error handling, retry management, context optimization, privacy filtering, prompt injection screening and skill evidence validation.

Successfully verified real AI analysis through the website.

Achieved 187/187 passing automated tests and resolved the previously observed SQLite resource warning in the latest verification run.

The application performs local AI inference without paid per-request AI API charges.

## 51. Day 7 Planned Objectives

Day 7 will focus on expanding the resume analysis engine.

Planned features:

- Expanded AI analysis schema.
- Target role requirement analysis.
- Detailed technical skill extraction.
- Professional skill identification.
- Detailed skill gap analysis.
- Transparent resume-to-role match scoring.
- Personalized career roadmap.
- Recommended learning priorities.
- Practical project recommendations.
- Interview preparation questions.
- Resume improvement suggestions.
- Expanded results dashboard.
- Validation of generated recommendations.
- Automated feature testing.

Any resume match score will be presented as an application-generated estimate rather than an official employer ATS score or a guaranteed hiring prediction.

## 52. Git and Documentation Status

Repository:

https://github.com/SaiKarthikeya-Kataram/AI-Resume-Analyzer

Branch:

main

Planned commit message:

```text
Complete Day 6 local LLM integration, AI security and 187 automated tests
```

Before committing:

- Verify the Git working tree.
- Remove temporary test logs.
- Verify that `.env` remains ignored.
- Verify that private resumes are not tracked.
- Review changed files.
- Stage intended project changes.
- Commit Day 6 implementation and documentation.
- Push changes to GitHub.
- Verify local and remote branch status.

Git commit and push remain pending until terminal verification is completed.

## 53. Day 6 Completion Summary

- Technical implementation: Completed for the planned Day 6 scope.
- Real local AI inference: Verified.
- Flask AI integration: Verified.
- AI practice and regression stages: 82/82 passed.
- Main automated tests: 187/187 passed.
- Latest resource warnings detected: 0.
- Day 6 revision: Completed.
- Documentation: Prepared.
- Git commit and push: Pending.
- Next learning day: Day 7.

Day 6 will be officially closed after documentation verification and the final GitHub push.

------

## 54. Final Day 6 Completion and GitHub Verification

**Final Completion Date:** 02 January 2027

### Topic Completion

- Topic 25 — PROJECT_LOG.md Documentation: Completed.
- Topic 26 — Git Commit and GitHub Push: Completed.
- Total Topics Completed: 26/26.
- Day 6 Learning Progress: 100%.

### Final Testing Results

- Flask Application Tests: 73/73.
- AI Integration Tests: 30/30.
- Authentication Tests: 30/30.
- Resume Parser Tests: 54/54.
- Total Automated Tests: 187/187.
- Automated Test Success Rate: 100%.
- AI Practice and Regression Stages: 82/82.
- Latest Resource Warnings Detected: 0.
- Final Resource Verification Execution Time: 9.649 seconds.

### GitHub Backup Verification

- Repository: https://github.com/SaiKarthikeya-Kataram/AI-Resume-Analyzer
- Branch: main
- Implementation Commit ID: ea6c1c8
- Full Implementation Commit Hash: ea6c1c8e2f7e8b1aa91fbf01eda972c81ab60f60
- Previous Commit: b8f737e
- Commit Status: Successful.
- Push Status: Successful.
- Branch Synchronization: Up to date with origin/main.
- Working Tree at Implementation Commit: Clean.

Commit message:

`Complete Day 6 local LLM integration, AI security and 187 automated tests`

Independent remote hash verification output was not recorded.

### Final Learning Assessment

- Day 6 Theoretical Assessment: 34/35.
- Day 6 Assessed Accuracy: 97.14%.
- Cumulative Theoretical Assessment: 445/466.
- Cumulative Assessed Accuracy: 95.49%.
- Final Examination: Skipped according to the updated learning preference.

### Final Achievement

Successfully integrated a real local Large Language Model into ResumeAI using Ollama and Qwen3 4B.

Implemented reusable AI services, structured responses, prompt engineering, performance optimization, error handling, retry management, privacy filtering, prompt injection screening and skill evidence validation.

Successfully verified real website AI inference and achieved 187 passing automated tests.

The application performs local AI inference without paid per-request AI API charges.

All planned Day 6 learning and implementation topics have been completed.

**DAY 6 STATUS: COMPLETED**

**NEXT: DAY 7 — Advanced AI Resume Analysis and Career Guidance Engine**

---
---

# DAY 7 — ADVANCED AI RESUME ANALYSIS AND CAREER GUIDANCE

## 1. Day Information

- Date: 02 January 2027
- Project: AI-Powered Resume Analyzer and Career Guidance
- Application Name: ResumeAI
- Developer: Sai Karthikeya Kataram
- Day: 7
- Total Topics: 29
- Learning Mode: Project Completion Mode
- Learning Distribution: 10% Theory and 90% Implementation
- Implementation and Testing Status: Completed
- Documentation Status: Prepared
- GitHub Backup Status: Pending verification

## 2. Day 7 Objectives

The primary objective of Day 7 was to transform the
basic resume analysis application into a complete
AI-powered resume analysis and career guidance system.

The application was extended to provide:

- Structured resume information extraction
- Dynamic target role requirement generation
- Technical and professional skill classification
- Skill normalization and categorization
- Detailed skill gap analysis
- Skill priority classification
- Resume-to-role match score
- Resume strengths and weaknesses
- Personalized career recommendations
- Career roadmap generation
- Learning priorities and milestones
- Portfolio project recommendations
- Interview question generation
- Interview answer guidance
- Resume improvement suggestions
- Advanced structured output validation
- Complete analysis dashboard
- Local AI performance monitoring
- Privacy and security verification

## 3. Complete Day 7 Syllabus

| No. | Topic | Status |
| --- | --- | --- |
| 01 | Resume Analysis and ATS Fundamentals | Completed |
| 02 | Target Role Requirement Analysis | Completed |
| 03 | Resume Information Extraction | Completed |
| 04 | Technical and Professional Skills | Completed |
| 05 | Skill Normalization and Categorization | Completed |
| 06 | Advanced Structured Output Schema | Completed |
| 07 | Advanced Prompt Engineering | Completed |
| 08 | Modular AI Analysis Architecture | Completed |
| 09 | Detailed Skill Gap Analysis | Completed |
| 10 | Skill Priority Classification | Completed |
| 11 | Resume-to-Role Match Score | Completed |
| 12 | Resume Strengths and Weaknesses | Completed |
| 13 | Personalized Career Recommendations | Completed |
| 14 | Career Roadmap Generation | Completed |
| 15 | Learning Priorities and Milestones | Completed |
| 16 | AI Project Recommendations | Completed |
| 17 | Interview Question Generation | Completed |
| 18 | Interview Answer Guidance | Completed |
| 19 | Resume Improvement Suggestions | Completed |
| 20 | Complete Analysis Engine Integration | Completed |
| 21 | Context and Performance Optimization | Completed |
| 22 | Advanced AI Response Validation | Completed |
| 23 | Flask Backend Integration | Completed |
| 24 | Advanced Results Dashboard | Completed |
| 25 | Automated Testing and Regression Testing | Completed |
| 26 | End-to-End Application Testing | Completed |
| 27 | Complete Day 7 Revision | Completed |
| 28 | PROJECT_LOG.md Documentation | Prepared |
| 29 | Git Commit and GitHub Push | Pending |

## 4. Learning Approach

Day 7 initially followed the topic-by-topic
learning approach.

After completing the first seven topics, the
learning strategy was changed to Project
Completion Mode.

The remaining implementation was organized
into five stages:

1. Core Analysis Engine
2. Career Guidance Engine
3. Complete Analysis Engine Integration
4. Advanced Results Dashboard and Testing
5. Revision, Documentation and GitHub Backup

The focus was placed on understanding the
architecture, implementing actual application
features, testing functionality and preparing
for technical interviews.

No additional theoretical quizzes were conducted.

## 5. Resume Analysis and ATS Fundamentals

Learned the purpose of resume analysis systems
and Applicant Tracking Systems.

Implemented a basic skill-overlap calculation
using Python sets.

Understood the difference between:

- Resume keyword matching
- AI-assisted resume analysis
- Employer-specific ATS evaluation
- Resume-to-role skill matching

The project does not claim to reproduce the
scoring system of a commercial ATS.

## 6. Dynamic Target Role Analysis

Implemented AI-generated target role requirements.

The application accepts a free-text target role
instead of restricting users to a predefined
dropdown or hardcoded list.

Examples include:

- AI Engineer
- Machine Learning Engineer
- Data Scientist
- Python Developer
- Backend Developer
- Full Stack Developer
- Data Analyst
- DevOps Engineer

The target role is limited to 100 characters.

Role requirements are generated dynamically
using the local Qwen3 model.

The generated requirements represent typical
role expectations and are not verified
requirements from a specific employer.

## 7. Structured Resume Information Extraction

Implemented structured extraction of:

- Education
- Technical skills
- Professional skills
- Work experience
- Existing projects
- Certifications
- Achievements

Introduced evidence-based validation to reduce
unsupported resume information.

The AI is instructed not to invent experience,
qualifications, skills or achievements.

Empty information categories are supported.

## 8. Technical and Professional Skills

Implemented separate classification of technical
and professional skills.

Technical skills may include:

- Programming languages
- Frameworks
- Databases
- AI and machine learning technologies
- Development tools

Professional skills may include:

- Communication
- Teamwork
- Problem solving
- Leadership
- Time management

Implemented contextual evidence checking.

Skill evidence is classified as:

- mentioned
- needs_review
- not_found

Ambiguous statements such as currently learning
or no experience may require manual review.

The classification system uses heuristic checks
and is not a complete semantic understanding
system.

## 9. Skill Normalization and Categorization

Implemented skill alias normalization.

Examples:

- ML -> Machine Learning
- DL -> Deep Learning
- NLP -> Natural Language Processing
- JS -> JavaScript
- TS -> TypeScript
- OOP -> Object-Oriented Programming
- DSA -> Data Structures and Algorithms
- Python Programming -> Python
- Version Control (Git) -> Git

Implemented:

- Case-insensitive comparison
- Unicode normalization
- Whitespace normalization
- Duplicate removal
- Canonical skill names
- Skill category identification
- Unknown skill preservation

Normalization improves matching consistency
between resume skills and generated role
requirements.

## 10. Advanced Structured Output Schemas

Created:

analysis_schemas.py

Implemented reusable Pydantic schemas:

- StrictSchema
- ResumeProfile
- SkillRequirement
- RoleRequirements
- SkillAssessment
- SkillGapAnalysis
- MatchScore
- ResumeFeedback
- StrengthsWeaknesses
- RoadmapStage
- CareerRoadmap
- ProjectRecommendation
- InterviewQuestion
- ResumeImprovement
- CareerRecommendation
- CompleteResumeAnalysis

Implemented validation for:

- Required fields
- Field data types
- String lengths
- List lengths
- Allowed priority values
- Allowed difficulty values
- Skill evidence consistency
- Match score consistency
- Duplicate requirements
- Sequential roadmap stages
- Target role consistency
- Cross-schema consistency
- Unexpected fields

The complete analysis schema contains eleven
main analysis fields.

## 11. Advanced Prompt Engineering

Created:

analysis_prompts.py

Implemented reusable task-specific prompts.

Supported prompt tasks:

1. resume_extraction
2. role_requirements
3. resume_feedback
4. career_recommendations
5. career_roadmap
6. project_recommendations
7. interview_preparation
8. resume_improvements

The resume feedback prompt is available, but
the current production pipeline generates
feedback using deterministic Python logic.

Implemented common AI instructions for:

- Treating resume content as untrusted data
- Rejecting embedded instructions
- Avoiding invented qualifications
- Preserving evidence
- Returning structured JSON
- Avoiding unsupported hiring guarantees
- Avoiding unnecessary personal information
- Keeping responses concise

Implemented task-specific input validation
and prompt construction.

## 12. Stage 1 — Core Analysis Engine

Created:

analysis_engine.py

Implemented:

- execute_ai_task()
- validate_resume_profile()
- extract_resume_profile()
- normalize_role_requirements()
- generate_role_requirements()
- analyze_skill_gaps()
- calculate_match_score()
- prioritize_skill_gaps()
- generate_resume_feedback()
- analyze_resume_core()

The core analysis engine performs two
production AI tasks:

1. Resume information extraction
2. Target role requirement generation

Additional processing is performed using
Python logic.

Implemented:

- Structured response validation
- Context budget validation
- Resume evidence verification
- Skill normalization
- Skill comparison
- Match score calculation
- Priority-based skill gap organization
- Resume feedback generation
- AI performance metadata

Stage 1 automated tests: 25/25 passed.

## 13. Detailed Skill Gap Analysis

Implemented comparison between documented
resume skills and AI-generated role requirements.

Each assessment contains:

- Skill name
- Skill category
- Priority
- Evidence status
- Resume evidence

Priority values:

- high
- medium
- low

Evidence status values:

- mentioned
- needs_review
- not_found

Missing resume evidence does not prove that
the user lacks a particular skill.

## 14. Resume-to-Role Match Score

Implemented deterministic score calculation.

Formula:

Match Score =
(Matched Requirements / Total Requirements) * 100

Example:

Total requirements: 6
Matched requirements: 2
Missing requirements: 4
Needs review: 0

Match score: 33.33%

The current implementation uses equal-weight
skill matching.

Priority values organize recommendations but
do not currently change the numerical score.

The score is not an official ATS score or
probability of employment.

## 15. Resume Strengths and Weaknesses

Implemented evidence-based resume feedback.

Strengths are generated from documented
matching skills.

Weaknesses are generated from missing or
ambiguous resume evidence.

The feedback system does not claim that
missing resume evidence proves missing ability.

Feedback is generated using Python logic
instead of an additional production AI call.

## 16. Stage 2 — Career Guidance Engine

Created:

career_engine.py

Implemented:

- validate_core_analysis()
- prepare_career_context()
- generate_career_recommendations()
- generate_career_roadmap()
- generate_project_recommendations()
- generate_interview_preparation()
- generate_resume_improvements()
- validate_unique_items()
- validate_project_recommendations()
- generate_career_guidance()

The career guidance engine performs five
production AI tasks.

The engine uses compact structured information
from the core analysis instead of repeatedly
sending the complete original resume.

Implemented cross-schema validation,
duplicate detection and career guidance
metadata.

Stage 2 automated tests: 30/30 passed.

## 17. Personalized Career Recommendations

Implemented AI-generated career recommendations
based on:

- Target role
- Documented resume profile
- Skill assessments
- Identified learning priorities

Each recommendation includes:

- Title
- Recommendation
- Priority

The recommendations are personalized guidance
rather than guaranteed career outcomes.

## 18. Career Roadmap Generation

Implemented structured learning roadmaps.

Each roadmap stage includes:

- Stage number
- Title
- Estimated duration in weeks
- Priority
- Topics to learn
- Milestone

Implemented sequential stage validation.

The application calculates total roadmap
duration by adding the estimated durations
of the individual stages.

Learning durations are estimates and may
vary depending on user availability,
experience and learning progress.

## 19. AI Project Recommendations

Implemented personalized portfolio
project recommendations.

Each project contains:

- Project title
- Description
- Difficulty
- Required technologies
- Skills developed
- Estimated duration
- Suggested outcome

Implemented exact normalized duplicate
project title checking.

Project recommendations are intended to
help users develop relevant practical skills.

Suggested performance targets, technology
availability and costs require independent
verification.

## 20. Interview Preparation

Implemented AI-generated interview questions.

Each interview question contains:

- Question
- Technical or behavioral category
- Difficulty
- Related skill
- Answer guidance

The application encourages users to answer
using genuine knowledge and experience.

Interview guidance is not a substitute
for practical understanding.

## 21. Resume Improvement Suggestions

Implemented structured resume improvement
recommendations.

Each suggestion contains:

- Resume section
- Identified issue
- Suggested improvement
- Priority

Users are instructed not to invent skills,
qualifications, achievements or project
performance metrics.

## 22. Stage 3 — Complete Analysis Engine

Created:

complete_analysis.py

Implemented:

- validate_complete_analysis()
- combine_analysis()
- filter_output_privacy()
- create_legacy_analysis()
- build_metadata()
- analyze_resume_completely()

Integrated:

- Consent validation
- Input validation
- Prompt injection screening
- Personal information redaction
- Core analysis engine
- Career guidance engine
- Complete structured schema validation
- Recursive output privacy filtering
- Performance metadata aggregation
- Backward-compatible basic analysis output

The complete analysis engine returns:

- analysis
- advanced_analysis
- metadata

Stage 3 automated tests: 28/28 passed.

## 23. Complete Production AI Pipeline

The current production pipeline performs
seven AI tasks:

1. Resume extraction
2. Role requirement generation
3. Career recommendations
4. Career roadmap generation
5. Project recommendations
6. Interview preparation
7. Resume improvement suggestions

The following operations are handled
using deterministic Python logic:

- Skill normalization
- Evidence matching
- Skill gap analysis
- Match score calculation
- Skill prioritization
- Strength and weakness generation
- Schema validation
- Privacy filtering
- Performance aggregation

## 24. Context and Performance Optimization

Implemented modular AI tasks instead of
requesting the entire advanced analysis
in one large model response.

Benefits:

- Smaller individual prompts
- Smaller structured response schemas
- Easier validation
- Easier error identification
- Better modularity
- Reduced repeated resume content

The local model uses a configured context
length of 4096 tokens.

The configured output limit is 500 tokens
per AI request.

Context usage is estimated before requests.

Token estimation is approximate and does
not fully account for all schema overhead.

Large or complex responses may still
exceed the configured context or output
limits.

## 25. Local AI Configuration

AI Provider: Ollama

Model: qwen3:4b

Execution: Local inference

Hardware:

- Dell G15 5511
- Intel Core i7-11800H
- 16 GB RAM
- NVIDIA GeForce RTX 3050 Laptop GPU
- 4 GB VRAM

The project does not require a paid
external AI API.

AI API charges: INR 0

Hardware, electricity and other operating
costs are separate from AI API charges.

## 26. Real Complete AI Analysis Verification

Executed the complete analysis engine
using a synthetic resume and the real
local Qwen3 model.

Target role: AI Engineer

Observed results:

- Total requirements: 6
- Matched requirements: 2
- Missing requirements: 4
- Needs review: 0
- Match score: 33.33%
- Roadmap duration: 24 estimated weeks
- Project recommendations: 2
- Interview questions: 3
- Resume improvement suggestions: 3
- Career recommendations: 3

Observed AI performance:

- Total AI tasks: 7
- Total request attempts: 7
- Retries: 0
- Response time: 95.98 seconds
- Input tokens: 2487
- Output tokens: 1712
- Total tokens: 4199
- Effective output speed: 17.84 tokens/sec
- AI API charges: INR 0

These measurements represent one successful
test run and are not guaranteed performance
for every resume.

## 27. Flask Backend Integration

Updated:

app.py

Replaced the previous basic analysis
service with the complete analysis engine.

Integrated:

analyze_resume_completely()

The backend now passes:

- Basic analysis
- Advanced analysis
- AI metadata
- Document processing metadata

to the results template.

Existing authentication, consent validation,
upload validation, error handling and
security controls were retained.

## 28. Stage 4 — Advanced Results Dashboard

Updated:

templates/results.html

static/css/style.css

Implemented:

- Dynamic resume match score
- Match score progress bar
- Identified skills statistics
- Missing skill statistics
- AI API cost statistics
- Resume profile extraction display
- Technical skill display
- Professional skill display
- Education display
- Work experience display
- Existing project display
- Certification display
- Achievement display
- Detailed skill gap table
- Priority indicators
- Evidence status indicators
- Target role requirements
- Resume strengths
- Resume weaknesses
- Career recommendations
- Career roadmap timeline
- Learning milestones
- Project recommendation cards
- Expandable interview questions
- Interview answer guidance
- Resume improvement suggestions
- Individual AI task performance
- Document processing statistics
- Privacy and security statistics
- Quick section navigation

The previous upcoming-feature placeholders
were replaced with working analysis sections.

## 29. Responsive Frontend Implementation

Implemented responsive layouts using:

- CSS Grid
- Flexbox
- Media queries
- Responsive cards
- Horizontally scrollable tables
- Flexible text wrapping
- Responsive navigation
- Native HTML progress elements

Interview questions use native HTML
details and summary elements.

No additional JavaScript library was
required for expandable interview questions.

The dashboard retains the existing
ResumeAI light-blue visual design.

## 30. Privacy and Security Implementation

The complete pipeline retains and extends:

- User consent verification
- Input validation
- Prompt injection pattern screening
- Personal information redaction
- Resume evidence checking
- Structured response validation
- Recursive output privacy filtering
- Jinja2 automatic HTML escaping
- Authentication requirements
- CSRF protection
- Rate limiting
- Security response headers

Privacy checks reduce risk but do not
guarantee complete anonymization.

Pattern-based prompt injection detection
does not prevent every possible attack.

Resume analysis results are not yet
permanently stored in the database.

## 31. New Files Created

Production modules:

- analysis_engine.py
- analysis_prompts.py
- analysis_schemas.py
- career_engine.py
- complete_analysis.py

Learning and practice modules:

- advanced_prompt_practice.py
- advanced_prompt_validation_practice.py
- advanced_schema_practice.py
- advanced_schema_validation_practice.py
- resume_information_practice.py
- resume_information_validation_practice.py
- resume_matching_practice.py
- role_requirements_practice.py
- skill_classification_practice.py
- skill_classification_validation_practice.py
- skill_normalization_practice.py
- skill_normalization_validation_practice.py

New automated test modules:

- tests/test_analysis_engine.py
- tests/test_career_engine.py
- tests/test_complete_analysis.py

Total new files: 20

## 32. Existing Files Modified

- app.py
- static/css/style.css
- templates/results.html
- tests/test_ai_integration.py
- tests/test_app.py

Total existing implementation files modified: 5

Git diff statistics before documentation:

- Insertions: 2569
- Deletions: 221

These statistics cover tracked modifications
only and exclude the 20 untracked new files.

PROJECT_LOG.md is updated separately.

## 33. Standalone Practice Testing

| Practice Test Category | Passed |
| --- | ---: |
| Resume information validation | 15 |
| Skill classification validation | 15 |
| Skill normalization validation | 25 |
| Advanced schema validation | 30 |
| Advanced prompt validation | 25 |
| Total | 110 |

Standalone practice test result: 110/110

## 34. Complete Automated Regression Testing

| Test Module | Passed |
| --- | ---: |
| tests/test_app.py | 73 |
| tests/test_auth.py | 30 |
| tests/test_resume_parser.py | 54 |
| tests/test_ai_integration.py | 50 |
| tests/test_analysis_engine.py | 25 |
| tests/test_career_engine.py | 30 |
| tests/test_complete_analysis.py | 28 |
| Total | 290 |

Final regression test result:

Ran 290 tests in 5.461s

OK

- Passed: 290
- Failures: 0
- Errors: 0
- Success rate: 100%

The automated tests use an isolated
in-memory SQLite database.

AI integration tests use controlled
mock responses where appropriate.

The regression suite does not independently
prove real model accuracy or production
database behavior.

## 35. Day 7 New Automated Test Summary

New regression tests:

- Core analysis engine: 25
- Career guidance engine: 30
- Complete analysis engine: 28
- Advanced dashboard: 20

Total new regression tests: 103

Previous regression suite: 187

Updated regression suite: 290

Additional standalone practice tests: 110

Total new Day 7 automated test cases: 213

## 36. Advanced Dashboard Manual Verification

| No. | Verification | Result |
| --- | --- | --- |
| 01 | Analysis completes without server error | Passed |
| 02 | Dynamic match score displayed | Passed |
| 03 | Technical and professional skills separated | Passed |
| 04 | Education and existing projects displayed | Passed |
| 05 | Detailed skill gap table displayed | Passed |
| 06 | Skill priorities and evidence displayed | Passed |
| 07 | Target role requirements displayed | Passed |
| 08 | Strengths and weaknesses displayed | Passed |
| 09 | Career recommendations displayed | Passed |
| 10 | Career roadmap stages displayed | Passed |
| 11 | Roadmap duration and milestones displayed | Passed |
| 12 | Recommended projects displayed | Passed |
| 13 | Project technologies and skills displayed | Passed |
| 14 | Interview questions expand and collapse | Passed |
| 15 | Interview answer guidance displayed | Passed |
| 16 | Resume improvement suggestions displayed | Passed |
| 17 | AI performance and seven task details displayed | Passed |
| 18 | API cost displayed correctly | Passed |
| 19 | Sample personal contact information not exposed | Passed |
| 20 | Responsive mobile layout | Passed |

Manual verification result: 20/20

Verification was performed through the
actual running application and reported
by the developer.

## 37. Errors Encountered and Solutions

### Error 1 — Incorrect Retry Function Import

Problem:

request_ai_with_retry was initially imported
from the incorrect module.

Root cause:

The function belongs to ai_service.py,
not the generic retry module.

Solution:

Corrected the import to use ai_service.py.

Result:

Dynamic role requirement generation
continued successfully.

### Error 2 — Skill Normalization Mismatch

Problem:

The first real core analysis produced
a 0% match score despite documented
Python and Git skills.

Root cause:

The AI generated alternate skill names
such as Python Programming and
Version Control (Git).

Solution:

Extended the skill alias normalization
dictionary.

Result:

The corrected real analysis identified
matching Python and Git skills and
produced a 33.33% match score.

### Error 3 — Incorrect Privacy Function Return Handling

Problem:

The complete analysis pipeline rejected
a valid AI Engineer target role.

Root cause:

redact_personal_information() returns
a dictionary containing text and metadata.

The initial implementation incorrectly
treated the dictionary as a tuple.

Solution:

Accessed the returned values using
the text and metadata dictionary keys.

Updated recursive output filtering
to use the text key.

Result:

Privacy integration and complete
analysis tests passed.

### Error 4 — Outdated Mock AI Responses

Problem:

The previous AI integration tests used
a simplified analysis response.

The advanced dashboard required the
complete structured analysis schema.

Solution:

Expanded create_mock_result() to include
the complete advanced analysis structure.

Updated AI mock patch targets to use
analyze_resume_completely().

Result:

The test suite became compatible with
the complete analysis pipeline.

### Error 5 — Rupee Symbol Assertion Failure

Problem:

The first complete advanced dashboard
regression run produced:

Ran 290 tests in 6.047s

FAILED (failures=1)

Failed test:

test_08_api_cost_displayed

Root cause:

The HTML template contained the numeric
HTML entity for the Indian rupee symbol.

The browser displayed the correct symbol,
but the automated test searched the raw
HTML response for the decoded character.

Solution:

Imported html.unescape and updated the
general assertion helper to decode
HTML entities.

Dedicated XSS tests continued inspecting
raw HTML directly.

Result:

Ran 290 tests in 5.461s

OK

### Expected PDF Diagnostics

The test output contained:

invalid pdf header
EOF marker not found

These messages were generated during
invalid PDF rejection testing.

They did not represent failed tests.

## 38. Important Technical Concepts Learned

- Modular application architecture
- Separation of responsibilities
- Structured AI outputs
- Pydantic validation
- Cross-schema validation
- Prompt engineering
- Context optimization
- Skill normalization
- Evidence-based matching
- Deterministic scoring
- Local AI inference
- AI response validation
- Recursive privacy filtering
- Flask integration
- Jinja2 dynamic rendering
- Responsive CSS
- HTML entity decoding
- Mock-based testing
- Regression testing
- End-to-end verification

## 39. Important Interview Questions

### Q1. How does the complete project work?

The user submits a resume and target role.

Flask validates the request and processes
the resume.

The privacy layer redacts recognized
personal information.

The core analysis engine extracts
information and generates role requirements.

Python calculates skill gaps and match score.

The career engine generates personalized
guidance.

The complete engine validates and combines
the results.

Jinja2 renders the advanced dashboard.

### Q2. Why use multiple AI requests?

The application separates complex analysis
into smaller structured tasks.

This improves modularity and makes
validation and debugging easier.

The trade-off is additional inference
latency across multiple requests.

### Q3. Why use Pydantic?

Pydantic validates structured AI output
against predefined data schemas.

It checks data types, required fields,
constraints and cross-field consistency.

Schema validation does not guarantee
factual correctness.

### Q4. How is the match score calculated?

Matched requirements are divided by
total requirements and multiplied by 100.

The score is calculated using Python
instead of being generated directly
by the language model.

### Q5. Why use skill normalization?

The same skill may appear under
different names or abbreviations.

Normalization converts known aliases
into consistent canonical names.

This improves matching consistency.

### Q6. How do you reduce hallucinations?

The project uses structured prompts,
Pydantic validation, evidence checking
and deterministic calculations.

These controls reduce unsupported
outputs but cannot eliminate hallucinations.

### Q7. Why use Ollama?

Ollama allows the application to run
a language model locally without
requiring a paid external AI API.

It also reduces the need to transmit
resume content to an external AI provider.

### Q8. How do you protect resume privacy?

The application validates consent,
screens suspicious input and redacts
recognized personal information.

AI inference runs locally.

Generated output is filtered again.

The current redaction system is
heuristic and not complete anonymization.

### Q9. What is regression testing?

Regression testing verifies that
new features do not break existing
application functionality.

The project currently has a passing
290-test regression suite.

### Q10. What is mocking?

Mocking replaces external or expensive
dependencies with controlled responses
during testing.

The project mocks AI responses to
verify Flask behavior and dashboard
rendering without repeatedly executing
the local language model.

### Q11. What is HTML entity decoding?

HTML entity decoding converts encoded
HTML characters into their corresponding
readable characters.

Python provides html.unescape() for
this purpose.

### Q12. How does the application prevent XSS?

Jinja2 automatically escapes dynamic
HTML content.

Content Security Policy provides
an additional browser security layer.

Dedicated tests verify that generated
script tags are escaped.

### Q13. Is the match score an ATS score?

No.

It is an estimated skill-overlap score
based on documented resume evidence
and AI-generated typical role requirements.

### Q14. How are interview questions displayed?

The dashboard uses native HTML details
and summary elements.

This provides expandable content
without requiring additional JavaScript.

### Q15. What is the main architectural advantage?

The project separates document parsing,
privacy filtering, AI prompts, structured
schemas, analysis logic, career guidance,
Flask routing and frontend rendering.

This improves maintainability and
independent testing.

## 40. Current Project Limitations

- Permanent analysis history is not implemented.
- Advanced results are not yet stored in TiDB.
- Match scores are not employer-specific ATS scores.
- Role requirements are generated by the AI.
- Unfamiliar roles may produce weaker guidance.
- Free-text roles are not restricted by an IT whitelist.
- Skill classification may contain errors.
- Compound skill requirements may match incorrectly.
- Evidence matching is partly heuristic.
- The normalization dictionary is not exhaustive.
- Prompt injection screening is not comprehensive.
- Privacy filtering may miss personal information.
- AI-generated guidance may contain inaccuracies.
- Project recommendations may contain unrealistic targets.
- Context token estimation is approximate.
- The local model has limited context and output capacity.
- Complete analysis can take more than one minute.
- Seven AI requests increase overall latency.
- Partial analysis recovery is not implemented.
- The current pipeline fails if a required task fails.
- Scanned PDF OCR is not implemented.
- Production deployment is not completed.
- Automated tests do not prove model factual accuracy.
- SQLite tests do not replace production TiDB testing.

These limitations will be considered
during subsequent project development.

## 41. Commands Used

Python syntax verification:

python -m py_compile tests/test_ai_integration.py

Enable isolated testing:

$env:RESUMEAI_TESTING = "1"

Run complete regression suite:

python -m unittest discover -s tests -v

Save test output:

python -m unittest discover -s tests -q 2>&1 | Out-File -FilePath test_results.txt -Encoding utf8

Inspect final test results:

Get-Content test_results.txt -Tail 10

Inspect failure details:

Select-String -Path test_results.txt -Pattern "^FAIL:","^ERROR:","^AssertionError:"

Remove testing environment variable:

Remove-Item Env:RESUMEAI_TESTING

Remove temporary test output:

Remove-Item test_results.txt

Inspect repository changes:

git status

git diff --stat

git ls-files --others --exclude-standard

## 42. Overall Project Testing Progress

| Development Day | Regression Tests |
| --- | ---: |
| Day 2 | 20 |
| Day 3 | 40 |
| Day 4 | 80 |
| Day 6 | 187 |
| Day 7 | 290 |

The current regression suite contains
290 passing tests.

The counts represent the cumulative
regression suite at selected milestones
and must not be added together.

## 43. Day 7 Achievement Summary

- Core analysis engine implemented.
- Career guidance engine implemented.
- Complete analysis pipeline implemented.
- Advanced structured schemas implemented.
- Seven-task local AI pipeline integrated.
- Dynamic resume match score implemented.
- Detailed skill gap analysis implemented.
- Personalized career guidance implemented.
- Advanced responsive dashboard implemented.
- Standalone practice tests: 110/110.
- Automated regression tests: 290/290.
- Manual dashboard verification: 20/20.
- Real local AI execution verified.
- AI API charges: INR 0.
- Implementation blockers: None currently reported.
- GitHub backup: Pending final verification.

## 44. Day 8 Planned Objectives

Day 8 will focus on permanent analysis
history and dashboard integration.

Planned features:

- Analysis database model
- SQLAlchemy user-to-analysis relationship
- Structured analysis storage
- Privacy-aware data persistence
- Save analysis functionality
- User-specific analysis history
- Analysis detail pages
- Analysis deletion functionality
- Record ownership validation
- Dashboard statistics
- Integration of sidebar feature pages
- Database error handling
- History and ownership tests

Raw resume storage will be avoided
unless explicitly required and designed
with appropriate privacy controls.

## 45. Final Day 7 Status

Implementation: Completed

Manual Verification: Passed

Automated Regression Testing: Passed

Revision: Completed

Documentation: Prepared

Git Commit: Pending

GitHub Push: Pending

Final completion will be recorded after
the repository backup is verified.

---

## 46. Final Day 7 Completion and GitHub Verification

Completion Date: 02 January 2027
Completion Time: 05:46 PM IST

### Final Completion Status

- Topics completed: 29/29
- Implementation stages completed: 5/5
- Day 7 syllabus completion: 100%
- Standalone practice tests: 110/110
- Automated regression tests: 290/290
- Manual dashboard verification: 20/20
- Regression execution time: 5.461 seconds
- Test failures: 0
- Test errors: 0
- Real local AI execution: Verified
- Complete website integration: Verified
- AI API charges: INR 0

### Git Commit Information

Commit ID: 7095f5b

Commit Message:
Complete Day 7 advanced AI analysis career
guidance dashboard and 290 automated tests

Branch: main

Files committed: 26
New files: 20
Modified files: 6
Insertions: 12214
Deletions: 222

### GitHub Verification

- Git staging: Successful
- Git commit: Successful
- GitHub push: Successful
- Local and remote branches: Synchronized
- Working tree: Clean
- Sensitive path ignore rules: Verified

Repository:
https://github.com/SaiKarthikeya-Kataram/AI-Resume-Analyzer

### Final Topic Status

Topic 27: Completed
Topic 28: Completed
Topic 29: Completed

All 29 Day 7 topics are completed.

### Overall Project Progress

Day 1: Completed
Day 2: Completed
Day 3: Completed
Day 4: Completed
Day 5: Completed
Day 6: Completed
Day 7: Completed

Core development schedule completed: 7/10 days
Scheduled progress: 70%

The percentage represents scheduled development
days, not a measurement of production readiness.

### Next Development Day

Day 8: Analysis History, Database Persistence
and Dashboard Integration

DAY 7 STATUS: SUCCESSFULLY COMPLETED

---
