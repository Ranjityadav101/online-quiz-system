# 🎯 Online Quiz System — REST API Backend

A complete **Online Quiz System REST API Backend** built with **Python, Django, Django REST Framework, SQLite, and JWT Authentication**.

This project provides a backend platform for creating and managing online quizzes, questions, options, users, quiz attempts, automatic scoring, result history, leaderboard, and performance tracking.

The backend is designed using a modular Django application architecture and can later be connected with any frontend such as **HTML, CSS, JavaScript, React, Vue, Angular, or mobile applications**.

---

## 📌 Project Status

> 🚀 **Backend Development: Completed**
>
> 🚧 **Frontend Development: Planned**

Current project focuses on the complete backend REST API.

The future frontend will be developed separately using:

- HTML5
- CSS3
- Vanilla JavaScript

React is **not required** for the planned frontend.

---

# 📖 Table of Contents

- [Project Overview](#-project-overview)
- [Objectives](#-objectives)
- [Features](#-features)
- [User Roles](#-user-roles)
- [Technology Stack](#-technology-stack)
- [System Architecture](#-system-architecture)
- [Database Design](#-database-design)
- [Project Structure](#-project-structure)
- [Requirements](#-requirements)
- [Installation](#-installation)
- [Clone Repository](#-clone-repository)
- [Virtual Environment](#-virtual-environment)
- [Install Dependencies](#-install-dependencies)
- [Environment Configuration](#-environment-configuration)
- [Database Setup](#-database-setup)
- [Migrations](#-migrations)
- [Create Superuser](#-create-superuser)
- [Run Development Server](#-run-development-server)
- [Django Admin](#-django-admin)
- [API Authentication](#-api-authentication)
- [API Endpoints](#-api-endpoints)
- [Registration](#-registration)
- [Login](#-login)
- [Profile](#-profile)
- [Quiz APIs](#-quiz-apis)
- [Question APIs](#-question-apis)
- [Option APIs](#-option-apis)
- [Attempt APIs](#-attempt-apis)
- [Leaderboard APIs](#-leaderboard-apis)
- [Postman Testing](#-postman-testing)
- [Quiz Workflow](#-quiz-workflow)
- [Scoring System](#-scoring-system)
- [Negative Marking](#-negative-marking)
- [Result System](#-result-system)
- [Leaderboard](#-leaderboard)
- [Security](#-security)
- [Testing](#-testing)
- [Git and GitHub](#-git-and-github)
- [Contributing](#-contributing)
- [Troubleshooting](#-troubleshooting)
- [Future Improvements](#-future-improvements)
- [Roadmap](#-roadmap)
- [License](#-license)
- [Author](#-author)

---

# 🚀 Project Overview

The Online Quiz System is a backend application that allows users to participate in online quizzes through REST APIs.

The system provides separate permissions for administrators and participants.

### Administrators can:

- Create quizzes
- Update quizzes
- Delete quizzes
- Create questions
- Update questions
- Delete questions
- Create options
- Update options
- Delete options
- Set correct answers
- Publish quizzes
- Manage quiz content
- Monitor attempts

### Participants can:

- Register
- Login
- Authenticate using JWT
- View quizzes
- Attempt quizzes
- Submit answers
- Receive automatic scores
- View results
- View attempt history
- Check leaderboard
- Track performance

---

# 🎯 Objectives

The main objectives of this project are:

1. Build a complete RESTful backend.
2. Implement secure user authentication.
3. Implement role-based authorization.
4. Manage quizzes and questions.
5. Allow participants to attempt quizzes.
6. Automatically calculate results.
7. Store quiz attempt history.
8. Implement negative marking.
9. Provide leaderboard functionality.
10. Create a scalable backend architecture.
11. Provide APIs that can be connected to any frontend.
12. Provide a foundation for a production-ready online examination system.

---

# ✨ Features

## 🔐 Authentication

- User registration
- User login
- JWT access token
- JWT refresh token
- Protected APIs
- User profile
- Password hashing
- Authentication validation

---

## 👥 User Management

Users contain:

- Username
- Email
- First name
- Last name
- Password
- Role
- Active status

Available roles:

```text
ADMIN
PARTICIPANT

📊 Automatic Scoring

The system automatically evaluates submitted answers.

Example:

Total Questions     = 10
Correct Answers     = 8
Wrong Answers       = 1
Unanswered          = 1
Score               = 8
Percentage          = 80%
Certificate         = Eligible

➖ Negative Marking

The backend supports negative marking.

Example:

Correct Answer      +1
Wrong Answer        -0.25
Unanswered           0



🏆 Leaderboard

The leaderboard allows participants to compare their performance.

Possible leaderboard information:

Rank
Username
Quiz
Score
Percentage

Example:

-------------------------------------
Rank     User          Score
-------------------------------------
1        Student01     95
2        Student02     90
3        Student03     85


💻 Requirements

Before installing this project, make sure your system has:

Required
Python 3.x
pip
Git
Internet connection
Code editor such as VS Code
Web browser
Postman or another API testing tool
Recommended
Python 3.12+
VS Code
Git
Postman

Clone Repository - https://github.com/Ranjityadav101/online-quiz-system


python -m venv venv
venv\Scripts\activate