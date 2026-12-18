"""Generate Interview Q&A PDF for Job Application Tracker project."""

from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos

OUT = Path(__file__).resolve().parent / "Job-Application-Tracker-Interview-QA.pdf"

QA = [
    (
        "SECTION A: Project Introduction",
        [
            (
                "Q1. Explain your Job Application Tracker project in 45-60 seconds.",
                "I built a Spring Boot REST API that helps job seekers manage their job search. "
                "Users can register and log in with JWT authentication, create job applications, "
                "move them through a status workflow (Wishlist, Applied, OA, Interview, Offer, etc.), "
                "attach notes and interview records, and view a personal dashboard with status counts "
                "and upcoming interviews. Data is stored in MySQL with Flyway migrations, and every "
                "API call is scoped to the logged-in user so one user cannot access another user's data. "
                "I also exposed Swagger UI for API testing.",
            ),
            (
                "Q2. Why did you choose this project for your portfolio?",
                "It maps to a real-world problem and covers core junior backend skills: REST APIs, "
                "authentication, relational database design, ownership/security checks, pagination, "
                "and layered architecture. It is more meaningful than a basic CRUD todo app because "
                "it has a domain workflow, related entities (notes/interviews), and analytics.",
            ),
            (
                "Q3. What is the tech stack and why each choice?",
                "Java 21 and Spring Boot 3.4 for a modern enterprise backend stack. Spring Security + JWT "
                "for stateless API auth. Spring Data JPA for repository-based persistence. MySQL as a "
                "reliable relational DB. Flyway so schema changes are versioned in Git. Springdoc OpenAPI "
                "for interactive API docs. Maven for build and dependency management.",
            ),
        ],
    ),
    (
        "SECTION B: Architecture",
        [
            (
                "Q4. Explain the architecture of your project.",
                "It follows a layered design: Client -> Controller -> Service -> Repository -> MySQL. "
                "Controllers handle HTTP mapping and validation. Services contain business logic and "
                "ownership checks. Repositories talk to the database using Spring Data JPA. Cross-cutting "
                "security is handled by SecurityConfig and JwtAuthenticationFilter. Packages are split by "
                "domain: auth, user, security, application, note, interview, dashboard, config, common.",
            ),
            (
                "Q5. Why use Controller-Service-Repository instead of putting logic in controllers?",
                "Separation of concerns. Controllers stay thin and only deal with request/response. "
                "Services are reusable and easier to test. Repositories isolate persistence. This makes "
                "the code cleaner, reduces duplication, and matches how real Spring Boot teams structure APIs.",
            ),
            (
                "Q6. Explain the domain model / entity relationships.",
                "A User has many JobApplications. Each JobApplication can have many Notes and many Interviews. "
                "Foreign keys enforce relationships; notes and interviews cascade on delete with the parent "
                "application. ApplicationStatus, InterviewType, and InterviewResult are enums. This models "
                "a realistic job-search workflow instead of a single flat table.",
            ),
        ],
    ),
    (
        "SECTION C: Authentication & JWT (High Priority)",
        [
            (
                "Q7. How does user registration work in your project?",
                "POST /api/auth/register accepts fullName, email, and password. AuthService checks if the "
                "email already exists; if yes, it returns 409 Conflict. Otherwise it trims/normalizes the "
                "email to lowercase, hashes the password with BCryptPasswordEncoder, saves the User entity, "
                "and returns a UserResponse with id, fullName, and email. Register does not return a JWT; "
                "the user must login to get a token.",
            ),
            (
                "Q8. How does login and JWT generation work step by step?",
                "1) Client sends email and password to POST /api/auth/login. "
                "2) AuthService calls AuthenticationManager.authenticate with a UsernamePasswordAuthenticationToken. "
                "3) CustomUserDetailsService loads the user by email and wraps it in UserPrincipal. "
                "4) Spring Security compares the raw password with the stored BCrypt hash. "
                "5) On success, JwtService.generateToken creates a signed JWT with subject=email, claim userId, "
                "issuedAt, and expiration (24 hours). "
                "6) AuthResponse returns accessToken and tokenType Bearer.",
            ),
            (
                "Q9. What happens on a protected API request after login?",
                "The client sends Authorization: Bearer <token>. JwtAuthenticationFilter reads the header, "
                "extracts the email from the JWT using JwtService, loads UserDetails, and sets authentication "
                "in SecurityContextHolder. Then the controller/service runs. Services call "
                "SecurityUtils.currentUserId() to know who is logged in. If the token is missing/invalid, "
                "the request stays unauthenticated and protected endpoints return 401.",
            ),
            (
                "Q10. Why JWT instead of session-based authentication?",
                "JWT is stateless: the server does not store session state, which scales better for REST APIs "
                "and works well with Postman, mobile apps, or SPAs. The token itself carries identity claims. "
                "In this project SessionCreationPolicy is STATELESS and CSRF is disabled because we do not "
                "rely on cookie-based browser sessions.",
            ),
            (
                "Q11. Why do you hash passwords with BCrypt?",
                "Passwords must never be stored in plain text. BCrypt is a one-way salted hashing algorithm. "
                "Even if the database is leaked, attackers cannot easily reverse the hashes. On login we "
                "compare the incoming password against the stored hash using Spring Security's PasswordEncoder.",
            ),
            (
                "Q12. What claims are inside your JWT and why?",
                "Subject is the user's email (used to load UserDetails). A custom claim userId stores the "
                "database id so services can scope queries quickly via SecurityUtils.currentUserId(). "
                "The token also has issuedAt and expiration for validity checks.",
            ),
        ],
    ),
    (
        "SECTION D: Security & Data Isolation",
        [
            (
                "Q13. How do you prevent User A from accessing User B's applications (IDOR)?",
                "Authentication alone is not enough. In JobApplicationService, methods like getById, update, "
                "and delete call getOwnedApplication(id), which uses "
                "applicationRepository.findByIdAndUserId(id, currentUserId()). If the record is not owned by "
                "the current user, it returns 404. Notes and interviews similarly verify ownership through "
                "the parent application. This is object-level authorization.",
            ),
            (
                "Q14. Which endpoints are public and which are protected?",
                "Public: /api/auth/** (register, login), Swagger/OpenAPI paths, /error, and OPTIONS. "
                "Everything else requires authentication via JWT. This is configured in SecurityConfig "
                "using authorizeHttpRequests and a JwtAuthenticationFilter placed before "
                "UsernamePasswordAuthenticationFilter.",
            ),
            (
                "Q15. Why are DB_PASSWORD and JWT_SECRET environment variables?",
                "Hardcoding secrets in application.yml is unsafe if the repo is shared or pushed publicly. "
                "Environment variables keep secrets out of source control. In this project, "
                "password: ${DB_PASSWORD} and secret: ${JWT_SECRET} with .env.example documenting required values.",
            ),
        ],
    ),
    (
        "SECTION E: Applications, Notes, Interviews, Dashboard",
        [
            (
                "Q16. Explain the application status workflow.",
                "Statuses are modeled as an enum: WISHLIST, APPLIED, OA, INTERVIEW, OFFER, REJECTED, "
                "ACCEPTED, WITHDRAWN. Users can create an application with a status and later update only "
                "the status using PATCH /api/applications/{id}/status. This represents a real hiring pipeline.",
            ),
            (
                "Q17. How does search, filter, and pagination work?",
                "GET /api/applications accepts optional query params status, company, and q, plus Spring "
                "Pageable (page, size, sort). Default is size 10, sort createdAt DESC. The repository uses a "
                "JPQL query that always filters by userId and optionally by status, company LIKE, or free-text "
                "search on company/roleTitle. Results are mapped to PageResponse DTOs.",
            ),
            (
                "Q18. How are notes designed in your API?",
                "Notes belong to an application. Endpoints: GET/POST /api/applications/{applicationId}/notes "
                "and DELETE /api/notes/{noteId}. There is no update endpoint currently. Before creating or "
                "listing, the service verifies the application is owned by the current user.",
            ),
            (
                "Q19. How are interviews handled?",
                "Interviews store interviewAt, type (PHONE/VIRTUAL/ONSITE/HR/TECHNICAL/MANAGERIAL), "
                "meetingLink, result (PENDING/PASSED/FAILED/CANCELLED), and optional notes. APIs support "
                "list/create under an application and update/delete by interview id, always with ownership checks.",
            ),
            (
                "Q20. What does the dashboard summary return and how is it computed?",
                "GET /api/dashboard/summary returns totalApplications, a map of counts by status, and up to "
                "5 upcoming interviews. DashboardService uses repository aggregation "
                "countByStatusForUser(userId) and interviewRepository.findUpcomingForUser(userId, now), "
                "then limits to 5. All data is for the authenticated user only.",
            ),
        ],
    ),
    (
        "SECTION F: Database, Flyway, JPA",
        [
            (
                "Q21. Why use Flyway with hibernate.ddl-auto=validate?",
                "Flyway owns the schema through versioned SQL files (V1 users, V2 applications, V3 notes, "
                "V4 interviews). Hibernate validate only checks that entities match the existing schema. "
                "This avoids silent auto-schema changes in production and keeps migrations reviewable in Git.",
            ),
            (
                "Q22. What indexes did you add and why?",
                "On applications: index on user_id, composite (user_id, status), and (user_id, company). "
                "Most queries are per-user and often filtered by status or company, so these indexes improve "
                "list/search performance.",
            ),
            (
                "Q23. What is @Transactional and when do you use readOnly?",
                "@Transactional ensures a unit of work succeeds or rolls back together on write operations "
                "(create/update/delete). For read methods like get/search/dashboard, we use "
                "@Transactional(readOnly = true) as a hint for optimization and to avoid accidental writes.",
            ),
            (
                "Q24. Why use DTOs instead of returning JPA entities?",
                "Entities may contain sensitive or internal fields (like passwordHash) and lazy relationships. "
                "DTOs define a clean API contract, prevent accidental over-exposure, and decouple the database "
                "model from the external API shape.",
            ),
        ],
    ),
    (
        "SECTION G: Exception Handling & API Design",
        [
            (
                "Q25. How do you handle errors globally?",
                "GlobalExceptionHandler with @RestControllerAdvice handles ApiException (custom business "
                "errors), MethodArgumentNotValidException (validation), BadCredentialsException (login "
                "failures), and a generic Exception fallback. Responses use a consistent ErrorResponse "
                "with timestamp, status, message, and details.",
            ),
            (
                "Q26. Give an example of validation in your project.",
                "Request DTOs like RegisterRequest and ApplicationRequest use Jakarta Validation annotations "
                "(@NotBlank, @Email, etc.). Controllers accept @Valid @RequestBody. Invalid input returns "
                "400 with field-level messages from the global handler.",
            ),
            (
                "Q27. Why return 404 instead of 403 when another user's resource is requested?",
                "In this project, ownership miss returns 'Application not found' (404). This avoids "
                "confirming that a resource exists for another user (information hiding). Some systems use "
                "403; either approach is valid if intentional and consistent. Be ready to explain your choice.",
            ),
        ],
    ),
    (
        "SECTION H: Improvements, Gaps & Behavioral",
        [
            (
                "Q28. What are the limitations of your project right now?",
                "No automated tests yet, CORS is permissive, no refresh-token/logout flow, no frontend, "
                "no Docker/CI, notes cannot be updated, and production hardening (rate limiting, actuator, "
                "profiles) is incomplete. I already moved DB password and JWT secret to environment variables.",
            ),
            (
                "Q29. If you had one more week, what would you improve first?",
                "I would add unit/integration tests for AuthService and JobApplicationService ownership "
                "rules, then tighten CORS to known frontend origins, and add Docker Compose for MySQL + app "
                "so anyone can run it quickly. Tests give confidence; Docker improves demo reliability.",
            ),
            (
                "Q30. What challenges did you face and how did you solve them?",
                "Example answer: Getting JWT filter + SecurityContext wiring correct took iteration "
                "(public auth routes vs protected APIs). Another challenge was ensuring every query is "
                "user-scoped to prevent IDOR; I standardized on findByIdAndUserId helpers. Also, keeping "
                "Flyway migrations as source of truth required setting ddl-auto to validate.",
            ),
            (
                "Q31. How would you explain this project to a non-technical interviewer?",
                "It is like a personal CRM for job hunting. You create an account, save each job you apply "
                "to, track where you are in the process, keep notes, schedule interviews, and see a summary "
                "of your progress. Behind the scenes it is a secure web API with a database.",
            ),
            (
                "Q32. Is this project suitable for a junior Java developer resume? Why?",
                "Yes. It demonstrates Spring Boot REST development, security with JWT, JPA/MySQL, migrations, "
                "validation, pagination, and clean package structure. For junior roles, the ability to explain "
                "auth flow, ownership checks, and database design matters more than having a huge feature set.",
            ),
        ],
    ),
    (
        "SECTION I: Quick Fire (Short Answers)",
        [
            (
                "Q33. Port of the application?",
                "8090. Swagger UI: http://localhost:8090/swagger-ui.html",
            ),
            (
                "Q34. Default JWT expiry?",
                "86400000 ms = 24 hours.",
            ),
            (
                "Q35. Does register return a token?",
                "No. Only login returns accessToken. Register returns user profile fields.",
            ),
            (
                "Q36. How do you run the app locally?",
                "Set DB_PASSWORD and JWT_SECRET env vars, ensure MySQL is running, then mvn spring-boot:run.",
            ),
            (
                "Q37. What Flyway scripts exist?",
                "V1 users, V2 applications, V3 notes, V4 interviews.",
            ),
            (
                "Q38. Name the main security classes.",
                "SecurityConfig, JwtAuthenticationFilter, JwtService, JwtProperties, "
                "CustomUserDetailsService, UserPrincipal, SecurityUtils.",
            ),
        ],
    ),
]


class DocPDF(FPDF):
    def header(self):
        if self.page_no() == 1:
            return
        self.set_font("Helvetica", "I", 9)
        self.set_text_color(100, 100, 100)
        self.cell(
            0,
            8,
            "Job Application Tracker - Interview Q&A",
            new_x=XPos.LMARGIN,
            new_y=YPos.NEXT,
        )
        self.set_draw_color(200, 200, 200)
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(6)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")

    def cover(self):
        self.ln(35)
        self.set_font("Helvetica", "B", 24)
        self.set_text_color(20, 40, 80)
        self.multi_cell(
            0,
            11,
            "Job Application Tracker",
            align="C",
            new_x=XPos.LMARGIN,
            new_y=YPos.NEXT,
        )
        self.ln(3)
        self.set_font("Helvetica", "B", 16)
        self.set_text_color(40, 70, 120)
        self.multi_cell(
            0,
            9,
            "Interview Questions & Answers",
            align="C",
            new_x=XPos.LMARGIN,
            new_y=YPos.NEXT,
        )
        self.ln(10)
        self.set_font("Helvetica", "", 11)
        self.set_text_color(60, 60, 60)
        self.multi_cell(
            0,
            6,
            "Detailed Q&A based on the actual project implementation.\n"
            "Use this for junior Java / Spring Boot interview preparation.",
            align="C",
            new_x=XPos.LMARGIN,
            new_y=YPos.NEXT,
        )
        self.ln(14)
        self.set_font("Helvetica", "", 10)
        self.set_text_color(80, 80, 80)
        self.multi_cell(
            0,
            6,
            "Includes:\n"
            "- Project introduction & architecture\n"
            "- JWT register/login deep dive\n"
            "- Security & data isolation\n"
            "- Applications, notes, interviews, dashboard\n"
            "- Database / Flyway / JPA\n"
            "- Improvements & behavioral questions\n"
            "- Quick-fire revision answers",
            align="C",
            new_x=XPos.LMARGIN,
            new_y=YPos.NEXT,
        )

    def section_title(self, text):
        self.ln(4)
        self.set_x(self.l_margin)
        self.set_fill_color(30, 60, 110)
        self.set_text_color(255, 255, 255)
        self.set_font("Helvetica", "B", 12)
        self.multi_cell(0, 8, f"  {text}", fill=True, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(3)

    def question(self, text):
        self.set_x(self.l_margin)
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(20, 40, 80)
        self.multi_cell(0, 5.5, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(1)

    def answer(self, text):
        self.set_x(self.l_margin)
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(0, 110, 70)
        self.cell(0, 5, "Answer:", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.set_font("Helvetica", "", 9.5)
        self.set_text_color(30, 30, 30)
        self.multi_cell(0, 5.2, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        self.ln(3)


def build():
    pdf = DocPDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.add_page()
    pdf.cover()

    pdf.add_page()
    pdf.set_font("Helvetica", "B", 14)
    pdf.set_text_color(20, 40, 80)
    pdf.multi_cell(
        0,
        8,
        "How to use this guide",
        new_x=XPos.LMARGIN,
        new_y=YPos.NEXT,
    )
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(30, 30, 30)
    tips = [
        "Read each question aloud and answer without looking first.",
        "Then compare with the model answer and note missing points.",
        "Focus most on JWT flow, ownership checks, and architecture.",
        "Be honest about gaps (tests, CORS, Docker) and say what you would add next.",
        "Practice a live demo: register -> login -> create app -> note/interview -> dashboard.",
    ]
    for t in tips:
        pdf.set_x(pdf.l_margin)
        pdf.multi_cell(0, 5.5, f"- {t}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    for section, items in QA:
        pdf.add_page()
        pdf.section_title(section)
        for q, a in items:
            # Keep Q+A together when possible
            if pdf.get_y() > 250:
                pdf.add_page()
                pdf.section_title(section + " (continued)")
            pdf.question(q)
            pdf.answer(a)

    pdf.add_page()
    pdf.section_title("Final 60-second pitch (memorize)")
    pdf.answer(
        "I built a JWT-secured Job Application Tracker API with Spring Boot, MySQL, and Flyway. "
        "Users can manage applications through a hiring status workflow, attach notes and interviews, "
        "and view dashboard analytics. I designed it with layered architecture, DTO-based APIs, "
        "and per-user data isolation. Secrets are loaded from environment variables, and Swagger UI "
        "is available for testing. Next I would add automated tests, Docker, and tighter CORS."
    )

    pdf.ln(4)
    pdf.set_font("Helvetica", "I", 9)
    pdf.set_text_color(100, 100, 100)
    pdf.multi_cell(
        0,
        5,
        "Companion document: Job-Application-Tracker-Documentation.pdf\n"
        "Generated for junior Java / Spring Boot interview preparation.",
        new_x=XPos.LMARGIN,
        new_y=YPos.NEXT,
    )

    pdf.output(OUT)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    build()
