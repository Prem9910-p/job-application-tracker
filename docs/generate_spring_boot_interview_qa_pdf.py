"""Generate Spring Boot Interview Q&A PDF for junior Java interviews."""

from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos

OUT = Path(__file__).resolve().parent / "Spring-Boot-Interview-QA.pdf"

QA = [
    (
        "SECTION A: How to use this guide (current scenario)",
        [
            (
                "Q1. Why is Spring Boot asked in junior Java interviews?",
                "Most Java backend jobs use Spring Boot for REST APIs. Interviewers check whether you "
                "understand auto-configuration, dependency injection, REST controllers, JPA, validation, "
                "security, and configuration. In your current scenario you built a Spring Boot 3.4 Job "
                "Application Tracker with JWT, MySQL, Flyway, and Swagger. You should explain both Spring "
                "Boot concepts and how they appear in this project.",
            ),
            (
                "Q2. How should you answer Spring Boot questions?",
                "Use: definition, why Spring Boot, small annotation/code example, then one project link. "
                "Example: @RestController marks a class that returns JSON instead of a view. In my project, "
                "AuthController and JobApplicationController are REST controllers under /api/...",
            ),
            (
                "Q3. What Spring Boot topics are enough for a junior role?",
                "Must: Spring vs Spring Boot, starters, auto-configuration, IoC/DI, bean scopes, "
                "@RestController, request mapping, application.yml, profiles/env, JPA repositories, "
                "@Transactional, validation, exception handling, Spring Security + JWT basics, and how "
                "a request flows. Actuator, microservices, and advanced AOP can be high-level.",
            ),
        ],
    ),
    (
        "SECTION B: Spring and Spring Boot basics",
        [
            (
                "Q4. What is Spring Framework?",
                "Spring is a Java framework for building enterprise applications. Core ideas are IoC "
                "(Inversion of Control), Dependency Injection, AOP, and modules like Spring MVC, Spring "
                "Data, and Spring Security. Spring reduces boilerplate and makes applications loosely coupled.",
            ),
            (
                "Q5. What is Spring Boot? How is it different from Spring?",
                "Spring Boot is built on Spring and makes setup fast. It provides starters, "
                "auto-configuration, embedded servers (Tomcat), and production-ready defaults. With plain "
                "Spring you configure many beans and XML/Java config yourself. With Spring Boot, adding "
                "spring-boot-starter-web is enough to start a REST app with Tomcat.",
            ),
            (
                "Q6. What are the advantages of Spring Boot?",
                "Faster development, less configuration, embedded server, starter dependencies, easy "
                "externalized config, actuator/health support, and a large ecosystem. It is the default "
                "choice for modern Java REST APIs and microservices.",
            ),
            (
                "Q7. What is @SpringBootApplication?",
                "It is a convenience annotation combining @Configuration, @EnableAutoConfiguration, and "
                "@ComponentScan. Your main class JobApplicationTrackerApplication uses it. Component scan "
                "starts from package com.jobtracker, so controllers/services in subpackages are detected.",
            ),
            (
                "Q8. What does SpringApplication.run() do?",
                "It bootstraps the Spring Boot application: creates ApplicationContext, loads "
                "auto-configuration, registers beans, starts the embedded server, and runs the app. "
                "In your project: SpringApplication.run(JobApplicationTrackerApplication.class, args).",
            ),
            (
                "Q9. What are Spring Boot starters?",
                "Starters are curated dependency sets. spring-boot-starter-web brings Spring MVC, Jackson, "
                "and Tomcat. starter-data-jpa brings Hibernate and Spring Data. starter-security brings "
                "Spring Security. starter-validation brings Bean Validation. Your pom.xml uses these "
                "starters so you do not add every library manually.",
            ),
            (
                "Q10. What is auto-configuration?",
                "Spring Boot auto-configures beans based on classpath, properties, and existing beans. "
                "If spring-web is present, it configures DispatcherServlet. If a DataSource is configured, "
                "it sets up JPA. You can see conditions with debug logging. Auto-configuration is skipped "
                "if you define your own bean of the same type.",
            ),
            (
                "Q11. What is an embedded server?",
                "Spring Boot packages Tomcat (default) inside the app. You run a JAR or mvn spring-boot:run "
                "without installing a separate Tomcat. Your app listens on port 8090 from application.yml.",
            ),
            (
                "Q12. How do you run a Spring Boot application?",
                "From IDE, or mvn spring-boot:run, or mvn package then java -jar target/*.jar. In your "
                "README, local run is mvn spring-boot:run after setting DB_PASSWORD and JWT_SECRET.",
            ),
        ],
    ),
    (
        "SECTION C: IoC, Dependency Injection, Beans",
        [
            (
                "Q13. What is IoC (Inversion of Control)?",
                "IoC means the framework controls object creation and wiring, not your code with new. "
                "Spring creates beans and injects dependencies. Your AuthService does not construct "
                "UserRepository itself; Spring injects it through the constructor.",
            ),
            (
                "Q14. What is Dependency Injection? Types?",
                "DI is how IoC is applied: dependencies are provided from outside. Constructor injection "
                "(recommended), setter injection, and field injection (@Autowired on field). Your services "
                "and controllers use constructor injection, which makes dependencies required, testable, "
                "and final.",
            ),
            (
                "Q15. Why is constructor injection preferred?",
                "Dependencies are mandatory, the object is fully initialized after construction, fields "
                "can be final, and unit tests can pass mocks without Spring. Field injection hides "
                "dependencies and is harder to test. Interviewers like this answer.",
            ),
            (
                "Q16. What is a Spring Bean?",
                "A bean is an object managed by the Spring IoC container. Controllers, services, "
                "repositories, JwtService, SecurityConfig beans, and PasswordEncoder are beans. Spring "
                "creates them, injects them, and manages lifecycle.",
            ),
            (
                "Q17. @Component vs @Service vs @Repository vs @Controller?",
                "All are stereotypes that register beans. @Component is generic. @Service is for business "
                "logic. @Repository is for persistence and translates some DB exceptions. @Controller/"
                "@RestController is for web endpoints. In your project: AuthService is @Service, "
                "AuthController is @RestController, JwtProperties is @Component, repositories extend "
                "JpaRepository (Spring Data creates the bean).",
            ),
            (
                "Q18. What are bean scopes?",
                "Default is singleton: one shared instance per container. Other scopes: prototype (new "
                "instance each request to the bean), request, session, application (web). REST services "
                "are usually singleton. That is why they must be stateless: do not store one user's data "
                "in a service field.",
            ),
            (
                "Q19. Are singleton Spring beans thread-safe?",
                "The bean instance is shared across request threads. It is thread-safe only if you do not "
                "keep mutable request-specific state in fields. Your services use local variables and "
                "SecurityUtils.currentUserId() for the current request, which is the correct pattern.",
            ),
            (
                "Q20. What is @Autowired?",
                "@Autowired tells Spring to inject a dependency. On constructors, Spring Boot can inject "
                "without writing @Autowired if there is a single constructor. Your project constructors "
                "do not need @Autowired because of that.",
            ),
            (
                "Q21. What is @Configuration and @Bean?",
                "@Configuration marks a class that defines beans. @Bean on a method registers the returned "
                "object in the container. SecurityConfig uses @Bean for SecurityFilterChain, "
                "PasswordEncoder, AuthenticationManager, and CORS. OpenApiConfig uses @Bean to customize "
                "Swagger/OpenAPI with JWT bearer auth.",
            ),
        ],
    ),
    (
        "SECTION D: Spring MVC and REST APIs",
        [
            (
                "Q22. What is Spring MVC?",
                "Spring MVC is the web framework. DispatcherServlet is the front controller: it receives "
                "HTTP requests, finds the matching controller method, and writes the response. Spring Boot "
                "auto-configures this when starter-web is on the classpath.",
            ),
            (
                "Q23. @Controller vs @RestController?",
                "@Controller typically returns view names. @RestController = @Controller + @ResponseBody, "
                "so return values are written as JSON/XML. Your API uses @RestController because it is a "
                "JSON REST API, not a Thymeleaf UI.",
            ),
            (
                "Q24. Explain @RequestMapping and HTTP method annotations.",
                "@RequestMapping sets a base path. Method shortcuts: @GetMapping, @PostMapping, "
                "@PutMapping, @PatchMapping, @DeleteMapping. AuthController has @RequestMapping(\"/api/auth\") "
                "plus @PostMapping(\"/register\") and @PostMapping(\"/login\"). JobApplicationController "
                "uses CRUD mappings plus PATCH /{id}/status.",
            ),
            (
                "Q25. @PathVariable vs @RequestParam vs @RequestBody?",
                "@PathVariable reads from URL path: /api/applications/{id}. @RequestParam reads query "
                "params: status, company, q, page, size. @RequestBody converts JSON body into a Java DTO. "
                "Your list API uses query params; create/update use @RequestBody.",
            ),
            (
                "Q26. What is ResponseEntity?",
                "ResponseEntity lets you control HTTP status, headers, and body. Your create methods "
                "return 201 Created. Delete returns 204 No Content. Login returns 200 with AuthResponse. "
                "This is clearer than always returning 200.",
            ),
            (
                "Q27. How does JSON conversion work in Spring Boot?",
                "Jackson is auto-configured. Incoming JSON becomes a Java object (@RequestBody). Outgoing "
                "Java objects become JSON. DTOs like ApplicationRequest and AuthResponse are the JSON "
                "contract. Enums like ApplicationStatus are serialized as names such as APPLIED.",
            ),
            (
                "Q28. How does pagination work in Spring Data / your API?",
                "Spring can resolve Pageable from query params page, size, sort. Your controller uses "
                "@PageableDefault(size = 10, sort = \"createdAt\", direction = DESC). Repository search "
                "returns Page<JobApplication>, mapped to PageResponse. This avoids loading all rows.",
            ),
            (
                "Q29. What is CORS and how is it configured?",
                "CORS is a browser security rule for cross-origin calls. If a frontend on another origin "
                "calls your API, the server must allow it. SecurityConfig defines CorsConfigurationSource. "
                "Currently it is permissive (*), which is fine for local/dev demos but should be tightened "
                "for production.",
            ),
        ],
    ),
    (
        "SECTION E: Configuration",
        [
            (
                "Q30. application.properties vs application.yml?",
                "Both externalize configuration. YAML is hierarchical and readable. Your project uses "
                "application.yml for datasource, JPA, Flyway, JWT, server port, and Swagger paths.",
            ),
            (
                "Q31. How does Spring Boot bind configuration to Java?",
                "Use @Value(\"${...}\") for single values, or @ConfigurationProperties for a group. "
                "JwtProperties is @ConfigurationProperties(prefix = \"app.jwt\") and reads secret and "
                "expiration-ms. This is cleaner than scattering @Value everywhere.",
            ),
            (
                "Q32. How do environment variables work with Spring Boot?",
                "Spring Boot can read OS environment variables. Your yml uses ${DB_PASSWORD} and "
                "${JWT_SECRET}, and ${DB_USERNAME:jobtracker} with a default. Secrets stay out of source "
                "control. README and .env.example document the required variables.",
            ),
            (
                "Q33. What are Spring profiles?",
                "Profiles load environment-specific config: application-dev.yml, application-prod.yml, "
                "activated by spring.profiles.active. Your current project mainly uses one application.yml "
                "plus env vars. Mentioning profiles is a good improvement talking point.",
            ),
            (
                "Q34. What is the default server port and how did you change it?",
                "Default is 8080. Your project sets server.port: 8090 in application.yml. Swagger UI is "
                "http://localhost:8090/swagger-ui.html.",
            ),
            (
                "Q35. Order of configuration sources (high level)?",
                "Spring Boot has a priority order. Command-line args and environment variables generally "
                "override packaged application.yml. That is why production can inject DB_PASSWORD without "
                "editing the JAR. Exact order is detailed in Spring docs; juniors should know env overrides "
                "defaults.",
            ),
        ],
    ),
    (
        "SECTION F: Spring Data JPA and database",
        [
            (
                "Q36. What is JPA? What is Hibernate?",
                "JPA is a specification for ORM (Object-Relational Mapping). Hibernate is the most common "
                "JPA implementation. You map Java classes to tables and work with objects instead of "
                "writing all SQL. Spring Data JPA sits on top and generates repository implementations.",
            ),
            (
                "Q37. What is an Entity?",
                "An @Entity class maps to a table. @Id is the primary key. @GeneratedValue IDENTITY uses "
                "DB auto-increment. User, JobApplication, Note, and Interview are entities. Fields map to "
                "columns; relationships use @ManyToOne foreign keys.",
            ),
            (
                "Q38. What is a Spring Data JPA repository?",
                "JpaRepository provides CRUD: save, findById, findAll, delete. You can add derived query "
                "methods and @Query JPQL. UserRepository, JobApplicationRepository, NoteRepository, and "
                "InterviewRepository are interfaces; Spring creates implementations at runtime.",
            ),
            (
                "Q39. Derived query methods vs @Query?",
                "Derived methods follow naming: findByEmailIgnoreCase, existsByEmailIgnoreCase, "
                "findByIdAndUserId. Spring parses the method name. @Query is used for custom JPQL, like "
                "search by status/company/q and countByStatusForUser in JobApplicationRepository.",
            ),
            (
                "Q40. Why findByIdAndUserId instead of findById?",
                "findById only checks the primary key. findByIdAndUserId also checks ownership, so one "
                "user cannot load another user's application. This is object-level authorization on top "
                "of Spring Security authentication.",
            ),
            (
                "Q41. What is ddl-auto? Why validate in your project?",
                "ddl-auto controls Hibernate schema actions: none, validate, update, create, create-drop. "
                "Your project uses validate: Hibernate checks that entities match the existing schema and "
                "does not change tables. Flyway owns schema creation/changes.",
            ),
            (
                "Q42. What is Flyway and why use it with Spring Boot?",
                "Flyway is a migration tool. Versioned SQL files in src/main/resources/db/migration "
                "(V1 users, V2 applications, V3 notes, V4 interviews) run on startup. This keeps schema "
                "history in Git and is safer than Hibernate auto-update.",
            ),
            (
                "Q43. What is open-in-view? Why false?",
                "Open Session In View keeps the Hibernate session open during view rendering, which can "
                "hide lazy-loading issues and hold DB connections longer. Your project sets "
                "open-in-view: false, which is a better REST API default. Fetch data in the service layer "
                "and return DTOs.",
            ),
            (
                "Q44. What is @Transactional?",
                "@Transactional starts a transaction around a method. If the method throws a runtime "
                "exception, Spring rolls back. Write methods like create/update/delete are transactional. "
                "Read methods use @Transactional(readOnly = true). AuthService.register is transactional "
                "so the user save is one unit of work.",
            ),
            (
                "Q45. Lazy vs eager fetching (junior level)?",
                "Lazy loading fetches related data only when accessed. Eager loads immediately. For REST "
                "APIs, lazy is common, but you must access needed associations inside a transaction/"
                "service before returning DTOs. Your entities use ManyToOne to User/Application; services "
                "map to DTOs to avoid exposing JPA graphs.",
            ),
        ],
    ),
    (
        "SECTION G: Validation and exception handling",
        [
            (
                "Q46. How does validation work in Spring Boot?",
                "starter-validation provides Jakarta Bean Validation. DTOs use annotations like @NotBlank, "
                "@NotNull, @Size, @Email. Controllers add @Valid on @RequestBody. If validation fails, "
                "Spring throws MethodArgumentNotValidException.",
            ),
            (
                "Q47. What is @RestControllerAdvice?",
                "It is a global exception handler for REST controllers. GlobalExceptionHandler catches "
                "ApiException, validation errors, BadCredentialsException, and generic Exception, then "
                "returns a consistent ErrorResponse JSON. Clients always get a predictable error shape.",
            ),
            (
                "Q48. Why custom ApiException?",
                "It carries an HTTP status and message for business errors: 409 email already registered, "
                "404 application not found, 401 unauthenticated. The global handler converts it to the "
                "correct status instead of a generic 500.",
            ),
            (
                "Q49. What status codes does your API use?",
                "201 on create, 200 on successful read/update/login, 204 on delete, 400 validation, "
                "401 bad credentials or missing auth, 409 duplicate email, 404 owned resource not found. "
                "Knowing these shows you understand REST, not just annotations.",
            ),
        ],
    ),
    (
        "SECTION H: Spring Security and JWT",
        [
            (
                "Q50. What is Spring Security?",
                "Spring Security is the authentication and authorization framework. It uses a filter "
                "chain before controllers. Your SecurityConfig defines public routes, requires "
                "authentication for everything else, disables CSRF for a stateless JWT API, and sets "
                "session policy to STATELESS.",
            ),
            (
                "Q51. What is SecurityFilterChain?",
                "It is the modern Spring Security configuration bean that builds the filter chain. Your "
                "project permits /api/auth/**, Swagger, /error, and OPTIONS, then anyRequest().authenticated(). "
                "JwtAuthenticationFilter is added before UsernamePasswordAuthenticationFilter.",
            ),
            (
                "Q52. How does login work with AuthenticationManager?",
                "AuthService.login calls authenticationManager.authenticate with email and password. "
                "DaoAuthenticationProvider uses CustomUserDetailsService to load the user and "
                "BCryptPasswordEncoder to verify the password. On success, JwtService creates a token.",
            ),
            (
                "Q53. What is UserDetailsService?",
                "Spring Security uses it to load a user by username. CustomUserDetailsService loads User "
                "by email and wraps it in UserPrincipal, which implements UserDetails and also exposes "
                "the numeric user id.",
            ),
            (
                "Q54. How does JWT filter authentication work?",
                "JwtAuthenticationFilter reads Authorization: Bearer <token>. If present, it extracts "
                "email via JwtService, loads UserDetails, and sets UsernamePasswordAuthenticationToken in "
                "SecurityContextHolder. Later, SecurityUtils.currentUserId() reads UserPrincipal from "
                "that context. Invalid tokens clear the context; protected routes then fail as 401.",
            ),
            (
                "Q55. Why disable CSRF for this API?",
                "CSRF protection is mainly for cookie-based browser sessions. This API is stateless JWT: "
                "the client sends Authorization header, not a session cookie. So CSRF is disabled. If you "
                "later used cookie sessions, CSRF should be enabled.",
            ),
            (
                "Q56. Why BCryptPasswordEncoder?",
                "Passwords must be hashed. BCrypt is a slow salted hash, which makes brute force harder. "
                "Register encodes the password before save. Login compares raw password with the stored "
                "hash. Plain passwords are never stored.",
            ),
            (
                "Q57. Session vs JWT in Spring Security?",
                "Traditional Spring Security can use server sessions and cookies. JWT is stateless: the "
                "token carries identity, server does not store login session. Your project uses STATELESS "
                "sessions and JWT for REST clients like Postman/Swagger.",
            ),
            (
                "Q58. Authentication vs authorization in your project?",
                "Authentication: JWT proves the user is logged in. Authorization: services check "
                "ownership with currentUserId and findByIdAndUserId / findByIdAndApplicationUserId. "
                "Being logged in is not enough to access another user's data.",
            ),
        ],
    ),
    (
        "SECTION I: Request flow, Swagger, testing, production basics",
        [
            (
                "Q59. Walk through one protected request in this project.",
                "Client calls GET /api/applications with Bearer token. Tomcat receives HTTP. Security "
                "filters run: JWT filter authenticates and sets SecurityContext. DispatcherServlet maps "
                "to JobApplicationController.list. Service reads currentUserId, repository runs a "
                "user-scoped query, DTOs are returned as JSON. If token is missing, the request never "
                "reaches business success and returns 401.",
            ),
            (
                "Q60. What is Swagger / OpenAPI in this project?",
                "Springdoc generates OpenAPI docs and Swagger UI. OpenApiConfig sets title and bearer JWT "
                "security so you can authorize in Swagger and call protected APIs. UI path is "
                "/swagger-ui.html, JSON is /v3/api-docs.",
            ),
            (
                "Q61. What is Spring Boot DevTools? (if asked)",
                "DevTools can restart the app on classpath changes and improve local DX. It is optional "
                "and not required in your current pom. For interviews, know it is a development helper, "
                "not a production dependency.",
            ),
            (
                "Q62. What is Spring Boot Actuator?",
                "Actuator exposes production endpoints like health, info, metrics. Your project does not "
                "include actuator yet. A good improvement answer: add actuator and expose /actuator/health "
                "for deployment checks.",
            ),
            (
                "Q63. How would you test a Spring Boot API?",
                "Unit tests mock repositories and test services. @WebMvcTest tests controllers with "
                "MockMvc. @SpringBootTest loads the full context. spring-boot-starter-test and "
                "spring-security-test are already in pom.xml, but src/test is still empty. Saying this "
                "honestly plus a plan to add tests is a strong junior answer.",
            ),
            (
                "Q64. What is the difference between @MockBean and @Mock?",
                "@Mock is Mockito and does not involve Spring. @MockBean replaces a bean in the Spring "
                "test context. Use @MockBean in Spring tests when a controller/service needs a fake "
                "repository or service.",
            ),
            (
                "Q65. How do you package and deploy a Spring Boot app?",
                "mvn package creates an executable JAR with embedded Tomcat. Run with java -jar. For "
                "production: externalize secrets, use HTTPS, a real DB, logging, health checks, and "
                "optionally Docker. Your current setup is local MySQL + env vars, which is fine for a "
                "portfolio but not a full production deployment.",
            ),
            (
                "Q66. Monolith vs microservices? Where does this project fit?",
                "A monolith is one deployable application. Microservices split features into independently "
                "deployable services. Your Job Tracker is a modular monolith: one Spring Boot app with "
                "packages for auth, applications, notes, interviews, dashboard. That is the right scope "
                "for a junior portfolio.",
            ),
        ],
    ),
    (
        "SECTION J: Annotations and keywords rapid round",
        [
            (
                "Q67. Important Spring Boot annotations in your project?",
                "@SpringBootApplication, @RestController, @RequestMapping/@GetMapping/@PostMapping, "
                "@PathVariable, @RequestParam, @RequestBody, @Valid, @Service, @Repository (via JPA), "
                "@Entity, @Transactional, @Configuration, @Bean, @ConfigurationProperties, "
                "@RestControllerAdvice, @ExceptionHandler.",
            ),
            (
                "Q68. What does @EnableConfigurationProperties do? Does your project need it?",
                "It enables a @ConfigurationProperties class. In Boot 2.2+/3, @ConfigurationProperties "
                "beans can be registered via @Component or @EnableConfigurationProperties. JwtProperties "
                "uses @Component + @ConfigurationProperties, so Spring binds app.jwt.* automatically.",
            ),
            (
                "Q69. What is @Transactional rollback default?",
                "By default, Spring rolls back on unchecked exceptions (RuntimeException and Error). "
                "Checked exceptions do not trigger rollback unless you configure rollbackFor. Your "
                "ApiException extends RuntimeException, so transactional writes roll back on those errors.",
            ),
            (
                "Q70. Filter vs Interceptor vs ControllerAdvice?",
                "A servlet/security Filter runs early around the request (JWT filter). A Spring MVC "
                "interceptor runs around controller handling. @ControllerAdvice handles exceptions/"
                "binding globally. Your JWT logic is a Filter; errors are handled by RestControllerAdvice.",
            ),
        ],
    ),
    (
        "SECTION K: Project-based Spring Boot questions",
        [
            (
                "Q71. Explain the layered architecture of your Spring Boot app.",
                "Controller handles HTTP and validation. Service contains business rules, transactions, "
                "and ownership checks. Repository talks to MySQL through Spring Data JPA. DTOs define "
                "API input/output. Config classes set security and OpenAPI. This keeps each layer's "
                "responsibility clear.",
            ),
            (
                "Q72. Why DTOs instead of returning entities?",
                "Entities are persistence models and may include lazy relations or internal fields. DTOs "
                "control the JSON contract, hide passwordHash, and prevent accidental API breakage if "
                "the table changes. ApplicationRequest/ApplicationResponse and UserResponse are examples.",
            ),
            (
                "Q73. How does register differ from login in Spring terms?",
                "Both are public POST endpoints. Register validates input, checks duplicate email, hashes "
                "password, saves User, returns UserResponse (201). Login uses AuthenticationManager, then "
                "JwtService, and returns AuthResponse with accessToken. Register does not create a JWT.",
            ),
            (
                "Q74. How does dashboard use Spring + JPA?",
                "DashboardController calls DashboardService.summary. The service uses "
                "countByStatusForUser for aggregation and findUpcomingForUser for interviews after now, "
                "then limits to 5. It is a read-only transactional method scoped to currentUserId.",
            ),
            (
                "Q75. What Spring Boot improvements would you add next?",
                "Automated tests, tighter CORS, Actuator health, Docker Compose, profiles for dev/prod, "
                "refresh tokens, and maybe note update API. Secrets are already moved to environment "
                "variables. This shows you know the current project and Spring production practices.",
            ),
        ],
    ),
    (
        "SECTION L: Quick-fire + closing pitch",
        [
            (
                "Q76. Spring vs Spring Boot in one line?",
                "Spring is the core framework. Spring Boot is an opinionated layer that auto-configures "
                "Spring apps and makes them production-ready quickly.",
            ),
            (
                "Q77. Default Spring Boot port?",
                "8080. This project uses 8090.",
            ),
            (
                "Q78. Default bean scope?",
                "singleton.",
            ),
            (
                "Q79. Which starter gives REST + Tomcat?",
                "spring-boot-starter-web.",
            ),
            (
                "Q80. Which annotation makes JSON REST controllers?",
                "@RestController.",
            ),
            (
                "Q81. How is schema managed here?",
                "Flyway migrations + Hibernate ddl-auto=validate.",
            ),
            (
                "Q82. Give a 45-second Spring Boot self introduction.",
                "I build REST APIs with Spring Boot 3 and Java 21. I understand auto-configuration, "
                "constructor-based dependency injection, layered controllers/services/repositories, JPA, "
                "validation, and global exception handling. In my Job Application Tracker I implemented "
                "JWT security with a custom filter, user-scoped queries, Flyway migrations, pagination, "
                "and Swagger. I can explain a request from HTTP entry to database and back as JSON.",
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
            "Spring Boot Interview Q&A - Junior Java / Backend",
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
        self.ln(28)
        self.set_font("Helvetica", "B", 24)
        self.set_text_color(20, 40, 80)
        self.multi_cell(
            0, 11, "Spring Boot", align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT
        )
        self.ln(2)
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
        self.ln(8)
        self.set_font("Helvetica", "", 11)
        self.set_text_color(60, 60, 60)
        self.multi_cell(
            0,
            6,
            "Detailed Spring Boot Q&A for junior Java / backend interviews.\n"
            "Aligned with the current scenario: Spring Boot 3.4 Job Application Tracker.",
            align="C",
            new_x=XPos.LMARGIN,
            new_y=YPos.NEXT,
        )
        self.ln(12)
        self.set_font("Helvetica", "", 10)
        self.set_text_color(80, 80, 80)
        self.multi_cell(
            0,
            6,
            "Covers:\n"
            "- Spring vs Spring Boot, starters, auto-config\n"
            "- IoC, DI, beans, scopes\n"
            "- REST controllers, JSON, pagination, CORS\n"
            "- application.yml, env variables, profiles\n"
            "- Spring Data JPA, Flyway, transactions\n"
            "- Validation and global exception handling\n"
            "- Spring Security + JWT\n"
            "- Request flow, Swagger, testing, deployment\n"
            "- Project-based answers and a 45-second pitch",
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
    pdf.multi_cell(0, 8, "How to practice", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(30, 30, 30)
    tips = [
        "Answer aloud first, then compare with the model answer.",
        "For every Spring annotation, point to a class in this project.",
        "Prioritize DI, REST flow, JPA, Security/JWT, and @Transactional.",
        "Practice explaining one request end-to-end on a whiteboard.",
        "Be honest about gaps (tests, Actuator, CORS) and say what you would add.",
    ]
    for t in tips:
        pdf.set_x(pdf.l_margin)
        pdf.multi_cell(0, 5.5, f"- {t}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    for section, items in QA:
        pdf.add_page()
        pdf.section_title(section)
        for q, a in items:
            if pdf.get_y() > 245:
                pdf.add_page()
                pdf.section_title(section + " (continued)")
            pdf.question(q)
            pdf.answer(a)

    pdf.add_page()
    pdf.section_title("Revision checklist before interview")
    checklist = [
        "Spring vs Spring Boot; starters; auto-configuration",
        "@SpringBootApplication meaning",
        "IoC and constructor injection",
        "Bean stereotypes and singleton scope",
        "@RestController, mappings, PathVariable/RequestParam/RequestBody",
        "application.yml and environment variables",
        "JPA entity + repository + @Query",
        "Flyway + ddl-auto=validate",
        "@Transactional and readOnly",
        "@Valid and @RestControllerAdvice",
        "SecurityFilterChain, JWT filter, BCrypt",
        "Walk through GET /api/applications with Bearer token",
    ]
    for item in checklist:
        pdf.set_x(pdf.l_margin)
        pdf.set_font("Helvetica", "", 10)
        pdf.set_text_color(30, 30, 30)
        pdf.multi_cell(0, 5.5, f"- {item}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.ln(6)
    pdf.set_font("Helvetica", "I", 9)
    pdf.set_text_color(100, 100, 100)
    pdf.multi_cell(
        0,
        5,
        "Companion files:\n"
        "- Spring-Boot-Interview-QA.pdf (this file)\n"
        "- Java-Core-Interview-QA.pdf\n"
        "- Computer-Fundamentals-Interview-QA.pdf\n"
        "- Job-Application-Tracker-Interview-QA.pdf\n"
        "- Job-Application-Tracker-Documentation.pdf",
        new_x=XPos.LMARGIN,
        new_y=YPos.NEXT,
    )

    pdf.output(OUT)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    build()
