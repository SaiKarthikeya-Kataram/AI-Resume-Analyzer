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