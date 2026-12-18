"""Generate Computer Fundamentals Interview Q&A PDF for junior developer interviews."""

from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos

OUT = Path(__file__).resolve().parent / "Computer-Fundamentals-Interview-QA.pdf"

QA = [
    (
        "SECTION A: How to use this guide (current scenario)",
        [
            (
                "Q1. Why do junior Java interviews ask Computer Fundamentals?",
                "Many companies (especially campus/fresher and junior backend roles) start with CS basics "
                "before Java or Spring. They want to know if you understand how software actually runs: "
                "hardware, OS, memory, networking, databases, and the internet. In your current scenario "
                "you have a Spring Boot REST API with MySQL and JWT. Interviewers may ask: what happens "
                "when a request hits localhost:8090, where is data stored, why HTTP 401 vs 404, and how "
                "TCP/HTTP/JSON fit together.",
            ),
            (
                "Q2. How should you answer fundamentals questions?",
                "Use: definition, simple example, why it matters. Keep it 30-60 seconds. If possible, "
                "connect one sentence to your project. Example: HTTP is the protocol browsers and clients "
                "use to talk to servers. My Job Tracker APIs are HTTP REST endpoints. Login is POST, list "
                "applications is GET, status update is PATCH.",
            ),
            (
                "Q3. What topics are enough for a junior interview?",
                "Must: hardware vs software, OS, process vs thread, RAM vs disk, number systems basics, "
                "data structures intro, DBMS/SQL basics, networking (IP, TCP, HTTP, DNS), client-server, "
                "REST/API basics, and simple security terms. Deep compiler design or CPU microarchitecture "
                "is usually not required for junior Java backend roles.",
            ),
        ],
    ),
    (
        "SECTION B: Computer basics",
        [
            (
                "Q4. What is a computer?",
                "A computer is an electronic machine that takes input, processes it using instructions, "
                "stores data, and produces output. Main parts: input devices, CPU, memory, storage, and "
                "output devices. Software (OS + applications) tells hardware what to do.",
            ),
            (
                "Q5. Hardware vs software?",
                "Hardware is the physical parts: CPU, RAM, SSD, keyboard, network card. Software is the "
                "programs: Windows, MySQL, IntelliJ, your Spring Boot JAR. Without software, hardware "
                "cannot do useful work. Without hardware, software cannot run.",
            ),
            (
                "Q6. What are the main components of a computer system?",
                "CPU (brain: fetch-decode-execute), RAM (temporary working memory), storage (HDD/SSD for "
                "permanent data), motherboard (connects parts), I/O devices, and network interface. Your "
                "app runs on CPU, keeps objects in RAM while running, and stores users/applications in "
                "MySQL on disk.",
            ),
            (
                "Q7. What is CPU? What does it do?",
                "CPU (Central Processing Unit) executes program instructions. It has ALU (calculations), "
                "control unit (coordinates), registers (very fast tiny storage), and cache. Clock speed "
                "and cores affect how much work it can do in parallel. A web server uses CPU to run Java "
                "bytecode via the JVM and handle many HTTP requests.",
            ),
            (
                "Q8. RAM vs ROM vs SSD/HDD?",
                "RAM is volatile: data is lost when power is off; it is fast and used while programs run. "
                "ROM is read-mostly firmware memory. HDD/SSD is permanent storage: OS, MySQL files, project "
                "code remain after shutdown. Rule of thumb: RAM = speed, disk = persistence.",
            ),
            (
                "Q9. What is cache memory?",
                "Cache is a small, very fast memory between CPU and RAM. Frequently used data is kept in "
                "cache so the CPU waits less. Levels are L1, L2, L3. In interviews, just say: cache speeds "
                "up access to hot data. At software level, caching (Redis, HTTP cache) is a similar idea.",
            ),
            (
                "Q10. Input and output devices?",
                "Input: keyboard, mouse, scanner, microphone. Output: monitor, printer, speakers. Some "
                "devices are both, like a touchscreen or network card (send/receive). Your API clients "
                "(Postman, browser, Swagger UI) are input/output channels for the backend.",
            ),
            (
                "Q11. What is software? Types?",
                "System software manages hardware and provides a platform: OS, drivers, utilities. "
                "Application software solves user problems: browser, Postman, your Job Tracker. "
                "Programming software helps developers: JDK, Maven, IDE.",
            ),
        ],
    ),
    (
        "SECTION C: Number systems and data representation",
        [
            (
                "Q12. Why do computers use binary?",
                "Digital circuits have two stable states: on/off, high/low, 1/0. Binary matches hardware. "
                "All text, images, and programs are ultimately stored as bits. 8 bits = 1 byte.",
            ),
            (
                "Q13. Binary, decimal, octal, hexadecimal?",
                "Decimal is base 10 (0-9). Binary is base 2 (0,1). Octal is base 8. Hexadecimal is base 16 "
                "(0-9, A-F). Hex is compact for memory addresses and colors. Example: decimal 10 = binary "
                "1010 = hex A.",
            ),
            (
                "Q14. What is a bit and a byte?",
                "Bit is the smallest unit (0 or 1). Byte is 8 bits. KB/MB/GB are larger units. A Java "
                "boolean is conceptually true/false; an int is 32 bits; a long is 64 bits. IDs in your "
                "entities are Long, so they use 64-bit integer storage in Java.",
            ),
            (
                "Q15. How is text stored? ASCII vs Unicode?",
                "Characters are mapped to numbers. ASCII is an older 7/8-bit set for English. Unicode "
                "(UTF-8/UTF-16) supports world languages. Java String uses Unicode. Your API JSON is "
                "typically UTF-8, so names like fullName can include many characters if the DB/collation "
                "supports it.",
            ),
        ],
    ),
    (
        "SECTION D: Operating System",
        [
            (
                "Q16. What is an Operating System?",
                "An OS is system software that manages hardware and provides services to applications: "
                "process management, memory management, file system, device I/O, and security. Examples: "
                "Windows, Linux, macOS. Your Spring Boot app runs on top of the OS; the OS gives it CPU "
                "time, memory, and network sockets.",
            ),
            (
                "Q17. Functions of an OS?",
                "Process scheduling, memory allocation, file management, device management, security/"
                "user accounts, and providing a user interface. Without an OS, every program would need "
                "to talk to hardware directly.",
            ),
            (
                "Q18. What is a process?",
                "A process is a program in execution, with its own memory space. Starting MySQL is a "
                "process. Running mvn spring-boot:run starts a Java process. Each process is isolated "
                "so one crash does not automatically destroy another process's memory.",
            ),
            (
                "Q19. Process vs thread?",
                "A process is an independent running program. A thread is a smaller unit of execution "
                "inside a process. Threads of the same process share heap memory but have their own stack. "
                "Creating threads is cheaper than creating processes. Your Spring Boot server handles "
                "many HTTP requests using a thread pool.",
            ),
            (
                "Q20. What is multitasking / multithreading?",
                "Multitasking means the OS runs multiple processes by switching CPU quickly. Multithreading "
                "means one process has multiple threads working at the same time (or concurrently). "
                "A web server is multithreaded so one slow request does not block all users.",
            ),
            (
                "Q21. What is context switching?",
                "Context switching is when the CPU saves one process/thread state and loads another. "
                "It lets many tasks share one CPU. Too many switches add overhead. Interviewers want "
                "this high-level idea, not OS kernel internals.",
            ),
            (
                "Q22. What is scheduling?",
                "Scheduling decides which process/thread runs next on the CPU. Common ideas: FCFS, "
                "Shortest Job First, Round Robin, Priority scheduling. Round Robin gives each task a "
                "time slice, which is fair for interactive systems.",
            ),
            (
                "Q23. What is deadlock? (OS view)",
                "Deadlock is when processes wait forever for resources held by each other. Classic "
                "conditions: mutual exclusion, hold and wait, no preemption, circular wait. Same idea "
                "exists in Java if two threads lock two resources in opposite order.",
            ),
            (
                "Q24. What is virtual memory?",
                "Virtual memory lets the OS use disk as extra memory when RAM is full (paging/swapping). "
                "Each process gets a virtual address space. This allows larger programs, but if the system "
                "swaps too much it becomes slow (thrashing).",
            ),
            (
                "Q25. What is a file system?",
                "A file system organizes files and folders on disk: names, permissions, paths, free space. "
                "Windows uses paths like C:\\Users\\...; Linux uses /home/... Your project files, Flyway "
                "SQL scripts, and MySQL data files all live on the file system.",
            ),
        ],
    ),
    (
        "SECTION E: Programming and software fundamentals",
        [
            (
                "Q26. What is an algorithm?",
                "An algorithm is a finite, step-by-step procedure to solve a problem. It should be clear, "
                "correct, and terminate. Example: login algorithm = find user by email, compare password "
                "hash, issue token if valid.",
            ),
            (
                "Q27. What is a flowchart?",
                "A flowchart is a diagram of an algorithm using shapes: start/end, process, decision, "
                "input/output. It helps explain logic before coding. Useful in fresher interviews.",
            ),
            (
                "Q28. Compiler vs interpreter?",
                "A compiler translates the whole program to machine/bytecode before running (javac). "
                "An interpreter executes source line by line (classic Python). Java is compiled to "
                "bytecode, then the JVM interprets/JITs it. So Java is hybrid.",
            ),
            (
                "Q29. High-level vs low-level language?",
                "High-level languages (Java, Python) are closer to human language and portable. Low-level "
                "languages (assembly, machine code) are closer to hardware and harder to write. Java is "
                "high-level and still fast enough for backend APIs.",
            ),
            (
                "Q30. What is source code, object code, executable?",
                "Source code is what you write (.java). The compiler produces bytecode (.class). The JVM "
                "runs that. For C, source compiles to object/machine code and links into an executable. "
                "Your JAR is a packaged set of compiled classes plus dependencies metadata.",
            ),
            (
                "Q31. What is debugging?",
                "Debugging is finding and fixing defects. Tools: breakpoints, logs, stack traces, unit "
                "tests. In a Spring app you often debug by checking request payload, JWT header, service "
                "logic, and SQL/Flyway errors.",
            ),
            (
                "Q32. What is an IDE?",
                "IDE (Integrated Development Environment) combines editor, compiler/build, debugger, and "
                "project tools. Examples: IntelliJ IDEA, VS Code/Cursor, Eclipse. For Java, IntelliJ is "
                "common; your current workspace is opened in Cursor.",
            ),
        ],
    ),
    (
        "SECTION F: Data structures and algorithms basics",
        [
            (
                "Q33. What is a data structure?",
                "A data structure is a way to organize data for efficient access and updates. Examples: "
                "array, linked list, stack, queue, tree, hash table, graph. Choosing the right structure "
                "affects speed and memory.",
            ),
            (
                "Q34. Array vs linked list (fundamentals)?",
                "Array: contiguous memory, index access is fast, size often fixed. Linked list: nodes "
                "with pointers, insert/delete can be easier, random access is slower. In Java, ArrayList "
                "is a dynamic array; LinkedList is a linked list.",
            ),
            (
                "Q35. What is a stack?",
                "Stack is LIFO: Last In, First Out. Operations: push, pop, peek. Used for function calls "
                "(call stack), undo, expression evaluation. JVM method calls use a stack.",
            ),
            (
                "Q36. What is a queue?",
                "Queue is FIFO: First In, First Out. Used for task scheduling, print spooling, message "
                "queues. A thread pool work queue is a practical backend example.",
            ),
            (
                "Q37. What is a hash table / hashing?",
                "Hashing maps a key to an index using a hash function, so lookup is usually very fast. "
                "Java HashMap is a hash table. Collisions happen when two keys map to the same bucket "
                "and are handled by chaining/tree structures.",
            ),
            (
                "Q38. What is time complexity? Big O?",
                "Time complexity describes how runtime grows with input size. Big O is the common notation: "
                "O(1) constant, O(log n) binary search, O(n) scan, O(n log n) good sort, O(n^2) nested "
                "loops. Juniors should explain with simple examples, not prove theorems.",
            ),
            (
                "Q39. Linear search vs binary search?",
                "Linear search checks elements one by one, O(n), works on unsorted data. Binary search "
                "repeatedly halves a sorted array, O(log n). Binary search needs sorted data.",
            ),
            (
                "Q40. Why does pagination matter? (fundamentals + your project)",
                "If you load all rows at once, memory and response time grow with data size. Pagination "
                "returns one page at a time (page, size). Your GET /api/applications uses Spring Pageable "
                "with default size 10. This is a practical application of efficient data access.",
            ),
        ],
    ),
    (
        "SECTION G: DBMS and SQL fundamentals",
        [
            (
                "Q41. What is a database? DBMS?",
                "A database is an organized collection of data. A DBMS is software to store, query, update, "
                "and secure that data. Examples: MySQL, PostgreSQL, Oracle, MongoDB. Your project uses "
                "MySQL 8.",
            ),
            (
                "Q42. DBMS vs RDBMS?",
                "DBMS is the general category. RDBMS stores data in tables with rows/columns and "
                "relationships (primary keys, foreign keys). MySQL is an RDBMS. Your users, applications, "
                "notes, and interviews are relational tables.",
            ),
            (
                "Q43. What is SQL?",
                "SQL (Structured Query Language) is used to define and query relational data. DDL: CREATE, "
                "ALTER. DML: INSERT, UPDATE, DELETE. DQL: SELECT. DCL: GRANT. In your project, Flyway "
                "runs versioned SQL to create tables.",
            ),
            (
                "Q44. Primary key vs foreign key?",
                "Primary key uniquely identifies a row (users.id). Foreign key references a primary key "
                "in another table (applications.user_id -> users.id). Foreign keys enforce relationships "
                "and integrity. In your schema, applications belong to a user.",
            ),
            (
                "Q45. What is normalization?",
                "Normalization organizes tables to reduce redundancy and update anomalies. 1NF: atomic "
                "values. 2NF: no partial dependency on composite key. 3NF: no transitive dependency. "
                "In practice for juniors: store user once, and applications reference user_id instead of "
                "repeating the full user record on every application.",
            ),
            (
                "Q46. What are ACID properties?",
                "Atomicity: transaction all-or-nothing. Consistency: data rules stay valid. Isolation: "
                "concurrent transactions do not corrupt each other. Durability: committed data survives "
                "crash. Relational databases like MySQL support ACID for transactional workloads. Spring "
                "@Transactional is the application-level way to group DB operations.",
            ),
            (
                "Q47. What is a transaction?",
                "A transaction is a unit of work that should succeed or fail together. Example: create "
                "application + related rows. If a later step fails, rollback restores previous state. "
                "COMMIT saves changes; ROLLBACK undoes them.",
            ),
            (
                "Q48. SQL vs NoSQL?",
                "SQL databases are relational, schema-based, strong consistency, good for joins and "
                "transactions. NoSQL (MongoDB, Redis, Cassandra) is often schema-flexible and used for "
                "documents, cache, or massive scale. Your project needs relationships and transactions, "
                "so MySQL is a natural fit.",
            ),
            (
                "Q49. What is an index?",
                "An index is a data structure (often B-Tree) that speeds up lookups, like a book index. "
                "Without index, DB may scan the whole table. Indexes slow down writes a bit and use extra "
                "space. Your applications table has indexes on user_id, (user_id, status), and "
                "(user_id, company) because queries are per-user and often filtered.",
            ),
            (
                "Q50. INNER JOIN vs LEFT JOIN (basics)?",
                "INNER JOIN returns matching rows from both tables. LEFT JOIN returns all left rows plus "
                "matches from right (nulls if no match). Joins combine users with their applications. "
                "Even if JPA hides SQL, interviewers still expect join basics.",
            ),
        ],
    ),
    (
        "SECTION H: Networking and internet fundamentals",
        [
            (
                "Q51. What is a computer network?",
                "A network connects computers so they can share data and services. LAN is local (home/"
                "office). WAN is wide area (internet). Your app talking to MySQL on localhost still uses "
                "networking concepts, even if both run on one machine.",
            ),
            (
                "Q52. What is an IP address?",
                "An IP address identifies a device on a network. IPv4 looks like 192.168.1.10. IPv6 is "
                "longer and designed for more addresses. localhost / 127.0.0.1 means this same machine. "
                "Your API runs at http://localhost:8090.",
            ),
            (
                "Q53. What is a port?",
                "A port is a numbered endpoint on a machine so multiple services can run together. MySQL "
                "commonly uses 3306. HTTP often uses 80, HTTPS 443. Your Spring Boot app uses 8090. "
                "IP + port uniquely locates a service.",
            ),
            (
                "Q54. What is DNS?",
                "DNS translates domain names (google.com) to IP addresses. Browsers use DNS before they "
                "can connect. For local development you often skip public DNS and use localhost.",
            ),
            (
                "Q55. TCP vs UDP?",
                "TCP is connection-oriented, reliable, ordered, used for HTTP, HTTPS, MySQL connections. "
                "UDP is connectionless, faster, no guaranteed delivery, used for video/games/DNS queries. "
                "REST APIs use HTTP over TCP because reliability matters.",
            ),
            (
                "Q56. What is the TCP/IP model (high level)?",
                "A layered model: Application (HTTP, DNS), Transport (TCP/UDP), Internet (IP), Network "
                "Access (Ethernet/Wi-Fi). Each layer has a job. Interviewers usually want this map, not "
                "packet-level detail.",
            ),
            (
                "Q57. What is HTTP?",
                "HTTP is the application protocol for web communication. Client sends a request; server "
                "sends a response. Request has method, URL, headers, optional body. Response has status "
                "code, headers, optional body. Your controllers are HTTP endpoints.",
            ),
            (
                "Q58. HTTP methods used in your project?",
                "GET reads data (list applications). POST creates (register, login, create application). "
                "PUT replaces/updates a resource. PATCH partially updates (status). DELETE removes. "
                "OPTIONS is used by browsers for CORS preflight.",
            ),
            (
                "Q59. Common HTTP status codes?",
                "200 OK, 201 Created, 204 No Content, 400 Bad Request (validation), 401 Unauthorized "
                "(not logged in / bad login), 403 Forbidden (logged in but not allowed), 404 Not Found, "
                "409 Conflict (email already registered), 500 Internal Server Error. Know these because "
                "your API uses several of them.",
            ),
            (
                "Q60. HTTP vs HTTPS?",
                "HTTPS is HTTP over TLS encryption. It protects data in transit (passwords, JWT). In "
                "production you should use HTTPS. Local development often uses HTTP on localhost.",
            ),
            (
                "Q61. What is a URL?",
                "URL identifies a resource: scheme://host:port/path?query. Example: "
                "http://localhost:8090/api/applications?status=APPLIED&page=0&size=10 . Path params "
                "identify one resource (/api/applications/5). Query params filter/paginate.",
            ),
            (
                "Q62. What is client-server architecture?",
                "Client requests a service; server processes and responds. Swagger UI / Postman / frontend "
                "are clients. Your Spring Boot app is the server. MySQL is another server that your app "
                "calls as a client. This separation lets many clients use one backend.",
            ),
            (
                "Q63. What is REST?",
                "REST is an architectural style for APIs using HTTP resources, stateless requests, and "
                "standard methods/status codes. Resources are nouns (/api/applications). Your project is "
                "a REST API: each request is independent; JWT carries identity instead of server session.",
            ),
            (
                "Q64. What is JSON?",
                "JSON is a lightweight text format for data exchange: objects, arrays, strings, numbers, "
                "booleans, null. Spring Boot uses Jackson to convert JSON request bodies into Java DTOs "
                "and Java objects back to JSON responses.",
            ),
            (
                "Q65. What is an API?",
                "API (Application Programming Interface) is a contract that lets programs talk. A REST "
                "API exposes URLs and JSON. Your README and Swagger document that contract: register, "
                "login, applications, notes, interviews, dashboard.",
            ),
        ],
    ),
    (
        "SECTION I: Web, security, and software engineering basics",
        [
            (
                "Q66. What is authentication vs authorization?",
                "Authentication proves who you are (login with email/password). Authorization decides "
                "what you can do. In your project, JWT authenticates the user. Ownership checks "
                "(findByIdAndUserId) authorize access so User A cannot read User B's applications.",
            ),
            (
                "Q67. What is hashing vs encryption?",
                "Hashing is one-way: you cannot get the original password back from a BCrypt hash. "
                "Encryption is two-way with a key: ciphertext can be decrypted. Passwords should be "
                "hashed, not encrypted. JWT is signed so it cannot be tampered with; signing is not "
                "the same as encrypting the payload.",
            ),
            (
                "Q68. What is a firewall / why local ports matter?",
                "A firewall controls which network traffic is allowed. If MySQL port 3306 is blocked, "
                "the app cannot connect to the DB. For local interviews, know that services listen on "
                "ports and security rules can allow or deny access.",
            ),
            (
                "Q69. What is SDLC?",
                "Software Development Life Cycle: requirements, design, implementation, testing, "
                "deployment, maintenance. Even a portfolio project follows this: you designed entities, "
                "implemented APIs, tested with Swagger/Postman, and documented run steps.",
            ),
            (
                "Q70. Waterfall vs Agile (basics)?",
                "Waterfall is sequential: finish one phase, then next. Agile is iterative: small "
                "increments, feedback, changing requirements. Many product teams use Agile/Scrum. For "
                "juniors, know the difference and that working software in small steps is valued.",
            ),
            (
                "Q71. What is version control? Git basics?",
                "Version control tracks code history and collaboration. Git is the most common tool. "
                "Repo, commit, branch, merge, pull, push. Flyway migrations are also a form of versioning, "
                "but for database schema. Interviewers often ask Git even in backend roles.",
            ),
            (
                "Q72. What is testing? Types a junior should know?",
                "Testing checks that software behaves as expected. Unit tests check one class/method. "
                "Integration tests check modules together (API + DB). Manual testing uses Postman/Swagger. "
                "Your project currently relies mainly on manual API testing; adding automated tests is a "
                "strong next improvement to mention.",
            ),
            (
                "Q73. What is a bug vs error vs exception (software view)?",
                "A bug is a defect in code/design. An error is a broader incorrect state. An exception "
                "is a runtime event in languages like Java that interrupts normal flow. Good backends "
                "catch expected problems (invalid input, missing resource) and return clear HTTP errors.",
            ),
        ],
    ),
    (
        "SECTION J: How fundamentals appear in your Job Tracker project",
        [
            (
                "Q74. What happens when you open Swagger and call an API?",
                "Browser/client sends an HTTP request to localhost:8090. OS delivers it to the Java "
                "process listening on that port. Spring maps the URL to a controller. If the route is "
                "protected, JWT is checked. Service logic runs, JPA talks to MySQL over a TCP connection "
                "to port 3306, then JSON is returned with an HTTP status code.",
            ),
            (
                "Q75. Why MySQL on disk, Java objects in RAM?",
                "RAM is fast but temporary. Objects like a User instance exist in heap while the request "
                "runs. Persistent business data must survive restarts, so it is stored in MySQL on disk. "
                "This is the practical meaning of volatile vs non-volatile memory.",
            ),
            (
                "Q76. Why does the app need environment variables?",
                "Secrets like DB_PASSWORD and JWT_SECRET should not be hardcoded in source files. "
                "Environment variables are OS-level configuration. This is a computer fundamentals + "
                "security practice: separate config from code.",
            ),
            (
                "Q77. Why localhost and ports in README?",
                "localhost means the same machine. Port 8090 identifies the Spring Boot service. "
                "Swagger UI is also on that port. If the app fails to start, a common cause is that "
                "the port is already in use by another process.",
            ),
            (
                "Q78. How do threads relate to your API?",
                "When two users call /api/applications at the same time, the server can handle them on "
                "different threads. That is why shared singleton beans must not store one user's data "
                "in instance fields. User identity is taken from the current request's security context.",
            ),
        ],
    ),
    (
        "SECTION K: Quick-fire revision",
        [
            (
                "Q79. CPU, RAM, SSD in one line each?",
                "CPU executes instructions. RAM holds running program data temporarily. SSD stores data "
                "permanently.",
            ),
            (
                "Q80. Process vs thread in one line?",
                "Process = running program with own memory. Thread = execution path inside a process, "
                "sharing memory with sibling threads.",
            ),
            (
                "Q81. TCP vs HTTP?",
                "TCP is a transport protocol that delivers reliable byte streams. HTTP is an application "
                "protocol that runs on top of TCP and defines requests/responses.",
            ),
            (
                "Q82. 401 vs 403 vs 404?",
                "401: not authenticated. 403: authenticated but not allowed. 404: resource not found "
                "(your project also returns 404 when an application is not owned by the current user).",
            ),
            (
                "Q83. Primary key vs unique key?",
                "Primary key uniquely identifies a row and cannot be null. A unique key also enforces "
                "uniqueness; in MySQL it may allow a null depending on definition. users.email is unique.",
            ),
            (
                "Q84. Give a 45-second Computer Fundamentals self introduction.",
                "I understand how software runs on a computer: OS, processes/threads, memory, and "
                "storage. I know networking basics: IP, ports, TCP, HTTP, and JSON REST APIs. I also "
                "know DBMS fundamentals: tables, keys, SQL, indexes, and transactions. In my Spring Boot "
                "Job Application Tracker, these ideas appear as HTTP endpoints on port 8090, MySQL "
                "persistence, JWT authentication, and paginated queries.",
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
            "Computer Fundamentals Interview Q&A - Junior Developer",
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
            0,
            11,
            "Computer Fundamentals",
            align="C",
            new_x=XPos.LMARGIN,
            new_y=YPos.NEXT,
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
            "Detailed CS fundamentals Q&A for junior Java / backend interviews.\n"
            "Aligned with the current scenario: Spring Boot REST API + MySQL project.",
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
            "- Computer basics, hardware, memory\n"
            "- Number systems\n"
            "- Operating system, process vs thread\n"
            "- Programming, compiler vs interpreter\n"
            "- Data structures and Big O basics\n"
            "- DBMS, SQL, ACID, indexes\n"
            "- Networking, HTTP, REST, JSON\n"
            "- Security, SDLC, Git, testing\n"
            "- How these ideas appear in your project",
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
        "After each topic, add one sentence from your Job Tracker project.",
        "Prioritize OS, networking/HTTP, DBMS/SQL, and REST status codes.",
        "If stuck, give definition + example + why it matters.",
        "Interviewers often jump from fundamentals to your project APIs.",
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
        "Hardware vs software; CPU, RAM, SSD",
        "Binary/byte basics",
        "OS functions; process vs thread; deadlock",
        "Compiler vs interpreter; Java hybrid model",
        "Stack, queue, array, hashing, Big O basics",
        "DBMS vs RDBMS; PK/FK; normalization idea",
        "ACID, transactions, indexes, JOIN basics",
        "IP, port, DNS, TCP vs UDP",
        "HTTP methods and status codes",
        "REST, JSON, client-server",
        "Authentication vs authorization; hashing vs encryption",
        "Explain one API call end-to-end in your project",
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
        "- Computer-Fundamentals-Interview-QA.pdf (this file)\n"
        "- Java-Core-Interview-QA.pdf\n"
        "- Job-Application-Tracker-Interview-QA.pdf\n"
        "- Job-Application-Tracker-Documentation.pdf",
        new_x=XPos.LMARGIN,
        new_y=YPos.NEXT,
    )

    pdf.output(OUT)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    build()
