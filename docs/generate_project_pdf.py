"""Generate Job Application Tracker project documentation PDF."""

from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos

OUT = Path(__file__).resolve().parent / "Job-Application-Tracker-Documentation.pdf"


class DocPDF(FPDF):
    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("Helvetica", "I", 9)
        self.set_text_color(100, 100, 100)
        self.cell(0, 8, "Job Application Tracker - Project Documentation", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_draw_color(200, 200, 200)
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(6)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")

    def h1(self, text):
        self.set_x(self.l_margin)
        self.set_font("Helvetica", "B", 18)
        self.set_text_color(20, 40, 80)
        self.multi_cell(0, 10, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(2)

    def h2(self, text):
        self.ln(3)
        self.set_x(self.l_margin)
        self.set_font("Helvetica", "B", 13)
        self.set_text_color(30, 60, 110)
        self.multi_cell(0, 8, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(1)

    def h3(self, text):
        self.ln(2)
        self.set_x(self.l_margin)
        self.set_font("Helvetica", "B", 11)
        self.set_text_color(40, 40, 40)
        self.multi_cell(0, 7, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(1)

    def body(self, text):
        self.set_x(self.l_margin)
        self.set_font("Helvetica", "", 10)
        self.set_text_color(30, 30, 30)
        self.multi_cell(0, 5.5, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(1)

    def bullet(self, text):
        self.set_x(self.l_margin)
        self.set_font("Helvetica", "", 10)
        self.set_text_color(30, 30, 30)
        self.multi_cell(0, 5.5, f"- {text}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    def code(self, text):
        self.set_x(self.l_margin)
        self.set_font("Courier", "", 8.5)
        self.set_text_color(40, 40, 40)
        self.set_fill_color(245, 245, 248)
        self.multi_cell(0, 4.5, text, fill=True, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(2)

    def kv_table(self, rows, col_widths=(55, 135)):
        usable = self.w - self.l_margin - self.r_margin
        w0, w1 = col_widths
        if w0 + w1 > usable:
            w1 = usable - w0
        self.set_x(self.l_margin)
        self.set_font("Helvetica", "B", 9)
        self.set_fill_color(30, 60, 110)
        self.set_text_color(255, 255, 255)
        self.cell(w0, 7, "Item", border=1, fill=True)
        self.cell(w1, 7, "Details", border=1, fill=True, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_text_color(30, 30, 30)
        fill = False
        for k, v in rows:
            bg = (240, 244, 250) if fill else (255, 255, 255)
            self.set_fill_color(*bg)
            self.set_x(self.l_margin)
            self.set_font("Helvetica", "B", 9)
            self.cell(w0, 6, k[:38], border=1, fill=True)
            self.set_font("Helvetica", "", 9)
            self.cell(w1, 6, v[:82], border=1, fill=True, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            fill = not fill
        self.ln(2)


def build():
    pdf = DocPDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.add_page()

    # Cover
    pdf.ln(30)
    pdf.set_font("Helvetica", "B", 26)
    pdf.set_text_color(20, 40, 80)
    pdf.multi_cell(0, 12, "Job Application Tracker", align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(4)
    pdf.set_font("Helvetica", "", 14)
    pdf.set_text_color(60, 60, 60)
    pdf.multi_cell(0, 8, "Project Documentation", align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(8)
    pdf.set_font("Helvetica", "", 11)
    pdf.multi_cell(
        0,
        6,
        "Spring Boot REST API for tracking job applications,\nnotes, interviews, and dashboard analytics.",
        align="C",
        new_x=XPos.LMARGIN,
        new_y=YPos.NEXT,
    )
    pdf.ln(12)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(80, 80, 80)
    pdf.multi_cell(
        0,
        6,
        "Tech: Java 21 | Spring Boot 3.4 | Spring Security + JWT\n"
        "MySQL 8 | Flyway | Spring Data JPA | Springdoc OpenAPI\n\n"
        "Version: 0.0.1-SNAPSHOT\n"
        "Audience: Junior Java / Backend portfolio project",
        align="C",
        new_x=XPos.LMARGIN,
        new_y=YPos.NEXT,
    )

    # 1. Overview
    pdf.add_page()
    pdf.h1("1. Project Overview")
    pdf.body(
        "Job Application Tracker is a multi-user REST API that helps job seekers "
        "register, log in, and manage their job search pipeline. Users can create "
        "applications, move them through a status workflow, attach notes and interview "
        "records, and view a personal dashboard with counts and upcoming interviews."
    )
    pdf.body(
        "Every data operation is scoped to the authenticated user, so one account "
        "cannot read or modify another user's records."
    )

    pdf.h2("1.1 Goals")
    for b in [
        "Demonstrate Spring Boot layered architecture (Controller -> Service -> Repository).",
        "Implement JWT-based authentication and authorization.",
        "Persist data with MySQL and version schema with Flyway.",
        "Support filtering, pagination, and dashboard analytics.",
        "Provide Swagger UI for API exploration.",
    ]:
        pdf.bullet(b)

    pdf.h2("1.2 Resume summary")
    pdf.body(
        "Developed a Job Application Tracker using Spring Boot, MySQL, Flyway, and JWT "
        "authentication, featuring application lifecycle tracking, notes/interviews, "
        "filtering, pagination, and dashboard analytics."
    )

    # 2. Tech stack
    pdf.h1("2. Tech Stack")
    pdf.kv_table(
        [
            ("Language", "Java 21"),
            ("Framework", "Spring Boot 3.4.2"),
            ("Security", "Spring Security + JJWT 0.12.6"),
            ("Persistence", "Spring Data JPA + Hibernate"),
            ("Database", "MySQL 8"),
            ("Migrations", "Flyway"),
            ("API docs", "Springdoc OpenAPI 2.8.4 (Swagger UI)"),
            ("Build tool", "Maven"),
            ("Server port", "8090"),
        ]
    )

    # 3. Features
    pdf.h1("3. Features")
    for b in [
        "User register and login with JWT access token",
        "Job application CRUD with status workflow",
        "Search, filter by status/company, and pagination",
        "Notes per application (create, list, delete)",
        "Interviews per application (create, list, update, delete)",
        "Dashboard summary: counts by status + upcoming interviews",
        "Per-user data isolation (ownership checks)",
        "Input validation and global exception handling",
        "Secrets via environment variables (DB_PASSWORD, JWT_SECRET)",
        "Swagger UI at /swagger-ui.html",
    ]:
        pdf.bullet(b)

    # 4. Architecture
    pdf.h1("4. Architecture")
    pdf.h2("4.1 Layered design")
    pdf.code(
        "Client (Postman / Swagger / Frontend)\n"
        "        |\n"
        "   Controller  (HTTP, validation)\n"
        "        |\n"
        "    Service    (business rules, ownership)\n"
        "        |\n"
        "   Repository  (JPA / queries)\n"
        "        |\n"
        "      MySQL\n"
        "\n"
        "Cross-cutting: JwtAuthenticationFilter + SecurityConfig"
    )

    pdf.h2("4.2 Package structure")
    pdf.code(
        "com.jobtracker\n"
        "  auth        - register / login\n"
        "  user        - User entity & repository\n"
        "  security    - JWT, filter, UserPrincipal, SecurityUtils\n"
        "  application - job applications & status workflow\n"
        "  note        - notes linked to applications\n"
        "  interview   - interview scheduling & results\n"
        "  dashboard   - summary analytics\n"
        "  config      - SecurityConfig, OpenApiConfig\n"
        "  common      - ApiException, ErrorResponse, GlobalExceptionHandler"
    )

    pdf.h2("4.3 Domain model")
    pdf.code(
        "User (1) ----< JobApplication (many)\n"
        "                    |\n"
        "                    +----< Note (many)\n"
        "                    |\n"
        "                    +----< Interview (many)"
    )
    pdf.body(
        "ApplicationStatus: WISHLIST, APPLIED, OA, INTERVIEW, OFFER, REJECTED, ACCEPTED, WITHDRAWN"
    )
    pdf.body(
        "InterviewType: PHONE, VIRTUAL, ONSITE, HR, TECHNICAL, MANAGERIAL"
    )
    pdf.body(
        "InterviewResult: PENDING, PASSED, FAILED, CANCELLED"
    )

    # 5. Auth
    pdf.h1("5. Authentication & Security")
    pdf.h2("5.1 Register")
    for b in [
        "POST /api/auth/register (public)",
        "Reject duplicate email (409 Conflict)",
        "Hash password with BCrypt before save",
        "Return user id, fullName, email (no JWT on register)",
    ]:
        pdf.bullet(b)

    pdf.h2("5.2 Login")
    for b in [
        "POST /api/auth/login (public)",
        "AuthenticationManager verifies email + password",
        "On success, JwtService creates token with subject=email and claim userId",
        "Token expiry: 24 hours (86400000 ms)",
        "Response: { accessToken, tokenType: Bearer }",
    ]:
        pdf.bullet(b)

    pdf.h2("5.3 Protected requests")
    for b in [
        "Client sends Authorization: Bearer <token>",
        "JwtAuthenticationFilter validates token and loads UserPrincipal",
        "SecurityContext is set for the request",
        "Services call SecurityUtils.currentUserId() for ownership checks",
        "Invalid/missing token on protected routes returns 401",
    ]:
        pdf.bullet(b)

    pdf.h2("5.4 Security config highlights")
    for b in [
        "SessionCreationPolicy.STATELESS",
        "CSRF disabled (stateless JWT API)",
        "Public: /api/auth/**, Swagger, /error, OPTIONS",
        "All other endpoints require authentication",
    ]:
        pdf.bullet(b)

    # 6. API
    pdf.h1("6. API Reference")
    pdf.h2("6.1 Auth")
    pdf.kv_table(
        [
            ("POST /api/auth/register", "Create account"),
            ("POST /api/auth/login", "Get JWT access token"),
        ],
        (75, 115),
    )

    pdf.h2("6.2 Applications")
    pdf.kv_table(
        [
            ("POST /api/applications", "Create application"),
            ("GET /api/applications", "List with filters & pagination"),
            ("GET /api/applications/{id}", "Get one application"),
            ("PUT /api/applications/{id}", "Update application"),
            ("PATCH .../{id}/status", "Update status only"),
            ("DELETE /api/applications/{id}", "Delete application"),
        ],
        (75, 115),
    )
    pdf.body(
        "List query params: status, company, q (search), page, size, sort "
        "(default size=10, sort=createdAt,DESC)."
    )

    pdf.h2("6.3 Notes")
    pdf.kv_table(
        [
            ("GET .../applications/{id}/notes", "List notes"),
            ("POST .../applications/{id}/notes", "Create note"),
            ("DELETE /api/notes/{noteId}", "Delete note"),
        ],
        (80, 110),
    )

    pdf.h2("6.4 Interviews")
    pdf.kv_table(
        [
            ("GET .../applications/{id}/interviews", "List interviews"),
            ("POST .../applications/{id}/interviews", "Create interview"),
            ("PUT /api/interviews/{id}", "Update interview"),
            ("DELETE /api/interviews/{id}", "Delete interview"),
        ],
        (85, 105),
    )

    pdf.h2("6.5 Dashboard")
    pdf.kv_table(
        [
            ("GET /api/dashboard/summary", "Status counts + upcoming interviews"),
        ],
        (75, 115),
    )

    # 7. Database
    pdf.h1("7. Database & Migrations")
    pdf.body(
        "Flyway is enabled. Hibernate ddl-auto is set to validate so the schema "
        "must come from migrations, not auto-update."
    )
    pdf.h3("Migration files")
    for b in [
        "V1__create_users.sql - users table",
        "V2__create_applications.sql - applications + indexes",
        "V3__create_notes.sql - notes (FK cascade)",
        "V4__create_interviews.sql - interviews (FK cascade)",
    ]:
        pdf.bullet(b)

    pdf.h3("Setup SQL")
    pdf.code(
        "CREATE DATABASE IF NOT EXISTS job_tracker;\n"
        "CREATE USER IF NOT EXISTS 'jobtracker'@'localhost' IDENTIFIED BY 'jobtracker';\n"
        "GRANT ALL PRIVILEGES ON job_tracker.* TO 'jobtracker'@'localhost';\n"
        "FLUSH PRIVILEGES;"
    )

    # 8. Config & run
    pdf.h1("8. Configuration & How to Run")
    pdf.h2("8.1 Environment variables")
    pdf.kv_table(
        [
            ("DB_USERNAME", "Optional; default jobtracker"),
            ("DB_PASSWORD", "Required MySQL password"),
            ("JWT_SECRET", "Required signing secret (32+ chars)"),
        ],
        (45, 145),
    )
    pdf.body("See .env.example in the project root. Do not commit real .env files.")

    pdf.h2("8.2 PowerShell (Windows)")
    pdf.code(
        '$env:DB_PASSWORD="jobtracker"\n'
        '$env:JWT_SECRET="change-me-to-a-long-random-secret-value"\n'
        "cd job-application-tracker\n"
        "mvn spring-boot:run"
    )

    pdf.h2("8.3 URLs")
    for b in [
        "App: http://localhost:8090",
        "Swagger UI: http://localhost:8090/swagger-ui.html",
        "OpenAPI JSON: http://localhost:8090/v3/api-docs",
    ]:
        pdf.bullet(b)

    pdf.h2("8.4 Quick test flow")
    for b in [
        "Register a user",
        "Login and copy accessToken",
        "Create an application with Authorization: Bearer <token>",
        "Add a note and an interview",
        "Call GET /api/dashboard/summary",
    ]:
        pdf.bullet(b)

    # 9. Interview talking points
    pdf.h1("9. Interview Talking Points")
    for b in [
        "Why JWT? Stateless, scalable for REST APIs and SPA/mobile clients.",
        "Why BCrypt? One-way salted hash; never store plain passwords.",
        "How is IDOR prevented? Services always filter by currentUserId / ownership.",
        "Why Flyway + validate? Schema is version-controlled; Hibernate only checks match.",
        "Why DTOs? Hide internal fields (passwordHash) and control API contract.",
        "Known improvements: tests, tighter CORS, Docker, refresh tokens, frontend.",
    ]:
        pdf.bullet(b)

    # 10. End
    pdf.h1("10. Document Info")
    pdf.body(
        "This PDF documents the Job Application Tracker backend as implemented in the "
        "local repository. It is intended for learning, portfolio presentation, and "
        "interview preparation for junior Java developer roles."
    )

    pdf.output(OUT)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    build()
