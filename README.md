# 📚 Library Management System

## 1. Overview

A **role-based Library Management System** built using **Django**, designed to manage books, users, and circulation workflows with a clear separation of responsibilities between **Admin**, **Librarian**, and **User** roles.

This project emphasizes **backend correctness**, **role-driven access control**, and **practical internal dashboards** rather than superficial UI effects.

---

## 2. Key Features

### 2.1 Authentication & Role Management

- User registration and login  
- Secure authentication using Django’s built-in auth system  
- Role-based access control with three roles:
  - Admin
  - Librarian
  - User
- Automatic redirection to role-specific dashboards after login

---

### 2.2 Admin Capabilities

- Dedicated **Admin Dashboard**
- Create users and assign roles (User / Librarian)
- Edit user profiles and roles
- View system overview and basic metrics
- Centralized control without relying on Django Admin panel

---

### 2.3 Librarian Capabilities

- **Librarian Dashboard** for daily operations
- Add new books to the library catalog
- Manage book copies (add / remove copies)
- Issue books to users
- Accept returned books
- View all active loans
- Inventory-style **table view** for book management

---

### 2.4 User Capabilities

- Personalized **User Dashboard**
- Browse available books
- View personal loan history
- Track borrowed books and due dates
- Clear separation from librarian/admin privileges

---

### 2.5 Circulation Management

- Book issue workflow
- Book return workflow
- Active loan tracking
- Automatic availability updates when books are issued or returned

---

## 3. Technology Stack

- **Backend:** Django (Python)
- **Database:** SQLite  
  *(Designed to be easily switched to PostgreSQL)*
- **ORM:** Django ORM
- **Frontend:** Django Templates + CSS
- **Authentication:** Django Auth System
- **Architecture:** Monolithic, role-based system

---

## 4. Project Structure


library_management_system/
├── accounts/        # Authentication & user management
├── catalog/         # Books & copies management
├── circulation/     # Issue, return, and loan logic
├── dashboard/       # Role-based dashboards
├── templates/       # HTML templates
├── static/          # CSS and static assets
└── core/            # Project settings & root URLs

## 5. Key Design Decisions

- Role-specific dashboards instead of a single generic interface
- Inventory-style tables for librarian workflows
- Business logic handled in views/services, not templates
- Clean separation of concerns across Django apps
- Focus on real-world usability for internal users (Admin & Librarian)

---

## 6. Current Status

- ✅ Core features implemented  
- ✅ Role-based access fully functional  
- ✅ Backend and frontend integrated  
- 🔒 Stable version **v1.0**

### Planned Enhancements (Optional)

- Search and filtering
- Pagination for large datasets
- Reports and analytics
- PostgreSQL deployment
- Production readiness improvements

---

## 7. Author

**Astitva Mishra**
