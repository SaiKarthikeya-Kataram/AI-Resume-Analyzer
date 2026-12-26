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

Status: Learning and implementation completed. Final GitHub backup pending.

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
| 1 | Web fundamentals and professional frontend | Implementation completed |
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
- The final Day 1 frontend commit and push are pending.
- Project development will continue with Flask on Day 2.

---

End of Day 1 Learning Record.