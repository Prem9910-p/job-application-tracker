"""Generate Java Core Interview Q&A PDF for junior Java / Spring Boot interviews."""

from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos

OUT = Path(__file__).resolve().parent / "Java-Core-Interview-QA.pdf"

QA = [
    (
        "SECTION A: How to use this guide (current scenario)",
        [
            (
                "Q1. Why should a junior Java + Spring Boot candidate revise Core Java first?",
                "Most junior backend interviews still start with Core Java before Spring. Interviewers "
                "check whether you understand classes, OOP, collections, exceptions, memory, and Java 8+ "
                "features. If Core Java is weak, it is hard to explain your project code clearly. In your "
                "current scenario, you have a Java 21 Spring Boot Job Application Tracker. You should be "
                "able to connect Core Java ideas to that code: User as a class/object, ApplicationStatus "
                "as an enum, lists of notes/interviews as collections, ApiException as custom exception "
                "handling, and DTOs as simple Java objects.",
            ),
            (
                "Q2. What Java version is this project using, and what should you say in interviews?",
                "The project uses Java 21 (see pom.xml: java.version=21) with Spring Boot 3.4. In interviews "
                "say: I write modern Java 21 code, but I am comfortable with Java 8+ ideas like lambdas, "
                "streams, Optional, and records if asked. Do not claim advanced JVM internals unless you "
                "can explain them simply.",
            ),
            (
                "Q3. How should you answer Core Java questions in a junior interview?",
                "Use a 4-step pattern: 1) short definition, 2) why it matters, 3) small Java example, "
                "4) link to real code if possible. Example: Encapsulation is hiding internal data and "
                "exposing controlled access. In my User class, fields are private and accessed via getters "
                "and setters. Keep answers 30-60 seconds unless they ask for more detail.",
            ),
        ],
    ),
    (
        "SECTION B: Java fundamentals",
        [
            (
                "Q4. What is Java? Why is it popular for backend jobs?",
                "Java is a high-level, object-oriented, platform-independent language. Source code compiles "
                "to bytecode, and the JVM runs that bytecode on any OS (Write Once, Run Anywhere). It is "
                "popular for backend because it is stable, has strong typing, rich libraries, good "
                "performance after JIT, and a huge enterprise ecosystem (Spring, Hibernate, etc.).",
            ),
            (
                "Q5. Explain JDK, JRE, and JVM.",
                "JVM (Java Virtual Machine) executes bytecode. JRE (Java Runtime Environment) is JVM + "
                "core libraries needed to run Java apps. JDK (Java Development Kit) is JRE + compiler "
                "(javac) and development tools. To develop, you need JDK. Your project uses JDK 21.",
            ),
            (
                "Q6. Is Java compiled or interpreted?",
                "Both. javac compiles .java source to .class bytecode. Then the JVM interprets bytecode "
                "and, for hot code, uses JIT (Just-In-Time) compilation to native machine code for speed. "
                "So Java is compiled to bytecode, then executed by the JVM.",
            ),
            (
                "Q7. What is bytecode?",
                "Bytecode is the intermediate instruction set produced by the Java compiler. It is not "
                "native machine code. The JVM on each platform understands bytecode and runs it. This is "
                "the key to platform independence.",
            ),
            (
                "Q8. What are the main features of Java?",
                "Object-oriented, platform independent, strongly typed, automatic memory management "
                "(garbage collection), exception handling, multithreading support, rich standard library, "
                "and a large ecosystem. Modern Java also includes functional features like lambdas and streams.",
            ),
            (
                "Q9. What is the difference between == and equals()?",
                "== compares references for objects (whether two variables point to the same object). "
                "For primitives, == compares values. equals() is used for logical equality and can be "
                "overridden. Always use equals() for String comparison of content. Example: "
                "String a = new String(\"hi\"); String b = new String(\"hi\"); a == b is false, "
                "a.equals(b) is true. In your project, email uniqueness is a data/DB concern, but in Java "
                "code you still compare strings with equals/ignoreCase, not ==.",
            ),
            (
                "Q10. What is the difference between primitive types and wrapper classes?",
                "Primitives (int, long, boolean, double, etc.) store actual values and are not objects. "
                "Wrappers (Integer, Long, Boolean, Double) are objects. Collections like List<Integer> "
                "need wrappers because generics work with objects. Autoboxing converts primitive to wrapper "
                "automatically; unboxing converts wrapper to primitive. In entities, you often use Long id "
                "because IDs can be null before persistence.",
            ),
        ],
    ),
    (
        "SECTION C: OOP (very important)",
        [
            (
                "Q11. What are the four pillars of OOP?",
                "Encapsulation, Inheritance, Polymorphism, and Abstraction. Junior interviews almost always "
                "ask this. Give a one-line meaning for each, then one project example.",
            ),
            (
                "Q12. Explain Encapsulation with a project example.",
                "Encapsulation means binding data and methods together and hiding internal state. In User, "
                "email and passwordHash are private. Other classes should not change them freely without "
                "going through methods. This protects invariants, like never exposing a raw password field. "
                "You store passwordHash, not the plain password.",
            ),
            (
                "Q13. Explain Inheritance. Does your project use it heavily?",
                "Inheritance is when a child class reuses fields/methods of a parent class (extends). "
                "Java supports single class inheritance. Your current project mostly uses composition and "
                "interfaces rather than deep inheritance. Example of inheritance in Java libraries: "
                "ArrayList extends AbstractList. Interviewers may still ask inheritance to test OOP basics. "
                "Also mention: prefer composition over inheritance when behavior can be combined flexibly.",
            ),
            (
                "Q14. Explain Polymorphism with examples.",
                "Polymorphism means one name, many forms. Compile-time polymorphism is method overloading "
                "(same method name, different parameters). Runtime polymorphism is method overriding "
                "(subclass provides its own implementation, decided at runtime via parent reference). "
                "Example: List list = new ArrayList(); list.add(...) uses List API, ArrayList implementation "
                "runs. In Spring, interfaces like UserDetailsService can have CustomUserDetailsService as "
                "the implementation; code depends on the interface.",
            ),
            (
                "Q15. Explain Abstraction. Abstract class vs interface?",
                "Abstraction hides implementation details and shows only essential behavior. An abstract "
                "class can have abstract and concrete methods, constructors, and instance fields. An "
                "interface mainly defines a contract; from Java 8 it can have default/static methods. "
                "A class can implement multiple interfaces but extend only one class. In your project, "
                "repositories extend JpaRepository (interface), and CustomUserDetailsService implements "
                "UserDetailsService.",
            ),
            (
                "Q16. Method overloading vs overriding?",
                "Overloading: same method name, different parameter list, usually same class. Return type "
                "alone is not enough to overload. Overriding: subclass redefines a parent method with the "
                "same signature. Overriding enables runtime polymorphism. Use @Override to avoid mistakes. "
                "In your code, AuthController has register() and login() as different methods; that is not "
                "overloading unless names are the same.",
            ),
            (
                "Q17. What is a constructor? Types?",
                "A constructor initializes a new object and has the same name as the class, with no return "
                "type. Default constructor is provided if you write none. Parameterized constructor accepts "
                "values. Constructor overloading is allowed. In Spring, your services use constructor "
                "injection, which is a recommended style because dependencies are required and final.",
            ),
            (
                "Q18. Can we overload or override constructors / main method?",
                "Constructors can be overloaded, not overridden (subclass constructors are not inherited). "
                "main() can be overloaded, but JVM starts only public static void main(String[] args). "
                "Spring Boot has its own main that calls SpringApplication.run(...).",
            ),
            (
                "Q19. What is the Object class and important methods?",
                "Every class in Java implicitly extends Object. Important methods: toString(), equals(), "
                "hashCode(), getClass(), clone(), wait/notify. If you override equals(), you must also "
                "override hashCode() so HashMap/HashSet work correctly.",
            ),
            (
                "Q20. Explain equals() and hashCode() contract.",
                "If two objects are equal by equals(), they must have the same hashCode(). If hashCodes "
                "differ, objects are not equal. Equal hashCodes do not guarantee equality (collision). "
                "HashMap uses hashCode to find a bucket, then equals to find the exact key. For entities, "
                "be careful using mutable fields in equals/hashCode; many teams use ID-based equality after "
                "persistence. Your project entities currently use default Object equality unless customized.",
            ),
        ],
    ),
    (
        "SECTION D: Keywords, access, static, final, this, super",
        [
            (
                "Q21. Access modifiers in Java?",
                "private: only same class. default (no modifier): same package. protected: same package + "
                "subclasses. public: everywhere. In your project, entity fields are private, and service "
                "classes are public so Spring can use them. Keep fields private to support encapsulation.",
            ),
            (
                "Q22. What is static?",
                "static members belong to the class, not to each object. static methods can be called "
                "without creating an instance. static variables are shared. static cannot directly access "
                "instance fields. SecurityUtils in your project has static helper methods like "
                "currentUserId() because it is a utility for reading the current SecurityContext.",
            ),
            (
                "Q23. What is final?",
                "final variable: cannot be reassigned after initialization. final method: cannot be "
                "overridden. final class: cannot be extended (String, Integer). final is used for "
                "constants and immutability. In services, dependencies are often final fields set by "
                "constructor, which makes them safe after construction.",
            ),
            (
                "Q24. this vs super?",
                "this refers to the current object. super refers to the parent class. this() calls another "
                "constructor of the same class. super() calls parent constructor. In a constructor, super() "
                "must be the first statement if used. Your User class does not extend a custom parent, so "
                "it implicitly calls Object's constructor.",
            ),
            (
                "Q25. What is the difference between String, StringBuilder, and StringBuffer?",
                "String is immutable: every modification creates a new object. StringBuilder is mutable and "
                "not synchronized (faster, preferred in single-thread code). StringBuffer is mutable and "
                "synchronized (thread-safe, slower). Use String for normal text, StringBuilder when doing "
                "many concatenations in a loop.",
            ),
        ],
    ),
    (
        "SECTION E: Strings (asked a lot)",
        [
            (
                "Q26. Why is String immutable in Java?",
                "Immutability makes strings safe to share, cache, and use as HashMap keys. It helps security "
                "(class loading, credentials in some cases), and the String pool can reuse literals. Once "
                "created, String content cannot change; methods like toLowerCase() return a new String. "
                "In AuthService you normalize email with trim() and toLowerCase(), which produce new strings.",
            ),
            (
                "Q27. What is the String Constant Pool?",
                "It is a special memory area (in heap) for string literals. String s1 = \"java\"; "
                "String s2 = \"java\"; s1 == s2 can be true because both refer to the same pooled literal. "
                "new String(\"java\") creates a new heap object outside that sharing. Prefer equals() for "
                "content comparison.",
            ),
            (
                "Q28. == vs equals for Strings in interview coding?",
                "Always use equals() or equalsIgnoreCase() for content. In your auth flow, emails are "
                "compared case-insensitively at the repository level (existsByEmailIgnoreCase / "
                "findByEmailIgnoreCase), which is the correct business rule because emails are usually "
                "case-insensitive.",
            ),
        ],
    ),
    (
        "SECTION F: Collections Framework",
        [
            (
                "Q29. What is the Collections Framework?",
                "It is a set of interfaces and classes to store and manipulate groups of objects: List, "
                "Set, Queue, Map, and implementations like ArrayList, HashSet, HashMap, TreeMap. It gives "
                "standard APIs for add, remove, search, sort, and iterate.",
            ),
            (
                "Q30. Array vs ArrayList?",
                "Array has fixed size and can store primitives or objects. ArrayList is a resizable array "
                "of objects (wrappers for primitives). ArrayList is slower than raw array for tiny tight "
                "loops, but much more convenient. In APIs you usually return List<NoteResponse>, not arrays.",
            ),
            (
                "Q31. ArrayList vs LinkedList?",
                "ArrayList uses a dynamic array: fast random access O(1), slower insert/delete in the middle "
                "because of shifting. LinkedList uses nodes: faster insert/delete at ends, slower random "
                "access O(n). For most app code, ArrayList is the default choice.",
            ),
            (
                "Q32. List vs Set vs Map?",
                "List: ordered, allows duplicates (ArrayList). Set: unique elements, no duplicates "
                "(HashSet). Map: key-value pairs, keys unique (HashMap). In dashboard summary, counts by "
                "status are naturally a Map-like structure (status name -> count). Upcoming interviews are "
                "a List.",
            ),
            (
                "Q33. HashMap internal working (junior level)?",
                "HashMap stores entries in buckets. It computes hashCode of the key, maps it to a bucket "
                "index, then uses equals to find the exact key. If many keys land in one bucket, Java 8+ "
                "can convert a long chain to a tree for better lookup. Average get/put is O(1). HashMap "
                "allows one null key and multiple null values. It is not thread-safe; use ConcurrentHashMap "
                "for concurrent access.",
            ),
            (
                "Q34. HashMap vs Hashtable vs ConcurrentHashMap?",
                "HashMap: not synchronized, allows null key. Hashtable: legacy, synchronized, no null key. "
                "ConcurrentHashMap: modern thread-safe map with better concurrency than locking the whole "
                "map. For a typical Spring singleton service, do not store request data in a shared HashMap "
                "without care; request data should stay local to the method.",
            ),
            (
                "Q35. HashSet vs TreeSet?",
                "HashSet is unordered, O(1) average, uses hashCode/equals. TreeSet is sorted, O(log n), "
                "uses compareTo/Comparator, no null. Use HashSet for uniqueness checks, TreeSet when you "
                "need sorted unique values.",
            ),
            (
                "Q36. Fail-fast vs fail-safe iterators?",
                "Fail-fast iterators (ArrayList, HashMap) throw ConcurrentModificationException if the "
                "collection is structurally modified during iteration (except via iterator.remove()). "
                "Fail-safe iterators (CopyOnWriteArrayList, ConcurrentHashMap) work on a snapshot or "
                "concurrent structure and do not throw that exception. For normal single-thread loops, "
                "fail-fast is fine.",
            ),
            (
                "Q37. Comparable vs Comparator?",
                "Comparable is implemented by the class itself (compareTo) for natural order. Comparator "
                "is an external strategy for custom order (compare). Example: sort applications by "
                "createdAt descending. Your list API already uses Spring Pageable/Sort, which is the "
                "backend equivalent of ordering rules.",
            ),
        ],
    ),
    (
        "SECTION G: Generics and type safety",
        [
            (
                "Q38. What are Generics? Why use them?",
                "Generics let you write type-safe reusable code, like List<String> instead of raw List. "
                "The compiler catches type mistakes early. You can write generic classes/methods. In your "
                "project, PageResponse<ApplicationResponse> is a generic DTO: one page wrapper can carry "
                "different item types.",
            ),
            (
                "Q39. What is type erasure?",
                "At runtime, generic type parameters are erased (List<String> becomes List). This keeps "
                "backward compatibility with older Java. You cannot do new T() or check instanceof List<String> "
                "directly because of erasure.",
            ),
            (
                "Q40. What are wildcards (? extends T and ? super T)?",
                "? extends T means a collection of T or subtypes (producer, good for reading). ? super T "
                "means T or supertypes (consumer, good for writing). PECS rule: Producer Extends, Consumer "
                "Super. Juniors are often asked the meaning, not to write complex generic APIs.",
            ),
        ],
    ),
    (
        "SECTION H: Exception handling",
        [
            (
                "Q41. What is an exception? Checked vs unchecked?",
                "An exception is an unexpected event that disrupts normal flow. Checked exceptions must be "
                "handled or declared (IOException, SQLException) and extend Exception but not RuntimeException. "
                "Unchecked exceptions extend RuntimeException (NullPointerException, IllegalArgumentException) "
                "and do not require throws. Errors (OutOfMemoryError) are serious JVM problems, not normal "
                "business exceptions.",
            ),
            (
                "Q42. try-catch-finally and try-with-resources?",
                "try contains risky code, catch handles the exception, finally always runs (cleanup). "
                "try-with-resources automatically closes resources that implement AutoCloseable, like "
                "streams or JDBC connections. Prefer try-with-resources over manual finally close.",
            ),
            (
                "Q43. throw vs throws?",
                "throw is used to actually throw an exception object: throw new ApiException(...). "
                "throws is used in a method signature to declare checked exceptions that callers must handle. "
                "In Spring REST apps, business errors are usually unchecked custom exceptions, then a global "
                "handler converts them to HTTP responses.",
            ),
            (
                "Q44. How does exception handling work in your project? (Core Java + Spring)",
                "Core idea: fail with a meaningful exception instead of returning confusing nulls. Your "
                "project has ApiException for business errors (email already registered, application not "
                "found). GlobalExceptionHandler catches ApiException, validation errors, bad credentials, "
                "and unexpected exceptions, then returns a consistent ErrorResponse. This is Core Java "
                "exception handling plus Spring @RestControllerAdvice.",
            ),
            (
                "Q45. Can we have multiple catch blocks? Order?",
                "Yes. Catch more specific exceptions before general ones. If you catch Exception first, "
                "later specific catches become unreachable and the compiler will error. In Java 7+, you "
                "can also catch multiple types in one block: catch (IOException | SQLException e).",
            ),
            (
                "Q46. What is NullPointerException and how to avoid it?",
                "NPE happens when you call a method or field on a null reference. Avoid with null checks, "
                "Objects.requireNonNull, Optional where appropriate, and not returning null collections "
                "(return empty list). In your services, missing records throw ApiException rather than "
                "returning null and causing NPE later.",
            ),
        ],
    ),
    (
        "SECTION I: Multithreading and concurrency basics",
        [
            (
                "Q47. Process vs thread?",
                "A process is a running program with its own memory. A thread is a smaller unit of "
                "execution inside a process. Threads in one process share heap memory but have their own "
                "stack. Java web servers handle many HTTP requests using a thread pool.",
            ),
            (
                "Q48. How do you create a thread in Java?",
                "Extend Thread and override run(), or implement Runnable and pass it to new Thread(runnable). "
                "Runnable is preferred because Java allows only one class inheritance, and tasks can be "
                "submitted to ExecutorService. Callable is like Runnable but returns a result and can throw "
                "checked exceptions.",
            ),
            (
                "Q49. What is the thread lifecycle?",
                "NEW (created), RUNNABLE (ready/running), BLOCKED (waiting for monitor lock), WAITING "
                "(wait/join without timeout), TIMED_WAITING (sleep/wait with timeout), TERMINATED (finished).",
            ),
            (
                "Q50. What is synchronization and why is it needed?",
                "If multiple threads modify shared mutable data, race conditions can occur. synchronized "
                "allows only one thread at a time into a critical section using a lock. Without it, counters "
                "or shared maps can become inconsistent. Spring singleton beans must be thread-safe: keep "
                "them stateless, or use concurrent data structures.",
            ),
            (
                "Q51. volatile vs synchronized?",
                "volatile guarantees visibility of a variable's latest value across threads, but not atomic "
                "compound operations like count++. synchronized provides mutual exclusion plus visibility. "
                "Use volatile for simple flags; use locks/atomics for counters.",
            ),
            (
                "Q52. What is a deadlock?",
                "Deadlock happens when two or more threads wait forever for locks held by each other. "
                "Example: Thread A holds lock1 and waits for lock2; Thread B holds lock2 and waits for "
                "lock1. Avoid by locking in a consistent order, using timeouts, and minimizing nested locks.",
            ),
            (
                "Q53. Is your Spring Boot app multithreaded?",
                "Yes. Tomcat/Jetty uses a worker thread pool. Each HTTP request is typically handled by "
                "one thread. Your controllers/services must not keep per-user mutable state in instance "
                "fields of singleton beans. In this project, user identity comes from SecurityContext for "
                "the current request, which is the correct request-scoped approach.",
            ),
        ],
    ),
    (
        "SECTION J: JVM memory and Garbage Collection",
        [
            (
                "Q54. Explain JVM memory areas simply.",
                "Heap: objects and instance data, shared by threads, managed by GC. Stack: each thread's "
                "method calls and local variables. Metaspace: class metadata. There is also program counter "
                "and native method stack. Interviewers mainly expect heap vs stack.",
            ),
            (
                "Q55. Stack vs Heap?",
                "Stack stores method frames and local primitives/references; it is fast and automatically "
                "cleared when a method returns. Heap stores objects created with new. A local User user "
                "variable on the stack can point to a User object on the heap. If no references remain, "
                "GC can reclaim the heap object.",
            ),
            (
                "Q56. What is Garbage Collection?",
                "GC automatically frees heap memory used by unreachable objects. You do not call free(). "
                "System.gc() is only a request, not a guarantee. Memory leaks in Java usually mean objects "
                "are still referenced (static lists, caches, listeners) so GC cannot collect them.",
            ),
            (
                "Q57. What is OutOfMemoryError vs StackOverflowError?",
                "OutOfMemoryError: heap or metaspace is exhausted. StackOverflowError: stack is exhausted, "
                "often due to infinite recursion. Both are Errors, not normal exceptions to catch in "
                "business logic.",
            ),
        ],
    ),
    (
        "SECTION K: Java 8+ features (must know in 2026 interviews)",
        [
            (
                "Q58. What is a lambda expression?",
                "A lambda is a short way to write an anonymous function: (a, b) -> a + b. It is used with "
                "functional interfaces (interfaces with one abstract method), like Runnable, Comparator, "
                "Predicate. Lambdas reduce boilerplate compared to anonymous classes.",
            ),
            (
                "Q59. What is a functional interface?",
                "An interface with exactly one abstract method. It may have default/static methods. "
                "@FunctionalInterface is optional but recommended. Common ones: Predicate<T>, Function<T,R>, "
                "Consumer<T>, Supplier<T>.",
            ),
            (
                "Q60. What are Streams? Intermediate vs terminal operations?",
                "Stream API processes collections in a declarative pipeline. Intermediate operations "
                "(filter, map, sorted) are lazy and return another stream. Terminal operations "
                "(collect, forEach, count, findFirst) trigger execution. Streams do not modify the source "
                "collection by default. In DashboardService you stream upcoming interviews, map to DTOs, "
                "limit to 5, and collect with toList().",
            ),
            (
                "Q61. map vs flatMap?",
                "map transforms each element to one result. flatMap transforms each element to a stream and "
                "flattens nested streams into one. Use flatMap for lists of lists.",
            ),
            (
                "Q62. What is Optional? How should it be used?",
                "Optional is a container that may or may not hold a value. It is mainly for return types "
                "to force callers to handle absence. Prefer orElseThrow / orElse / ifPresent. Do not overuse "
                "Optional as a field or method parameter. Your repositories return Optional<User> and "
                "Optional<JobApplication>, which is the correct JPA style.",
            ),
            (
                "Q63. What is the difference between forEach and a normal for loop?",
                "Both can iterate. A normal for/enhanced for is simple and easy to debug. Stream forEach "
                "is fine for side effects, but for transforming data prefer map/filter/collect. Do not use "
                "streams everywhere if a simple loop is clearer.",
            ),
            (
                "Q64. Default methods in interfaces?",
                "From Java 8, interfaces can have default methods with a body. This lets APIs evolve "
                "without breaking all implementors. List.stream() is a default method on Collection/List.",
            ),
        ],
    ),
    (
        "SECTION L: Java 17 / 21 features juniors should know",
        [
            (
                "Q65. What is a record in Java?",
                "A record is a compact immutable data carrier. Example: record UserResponse(Long id, String "
                "email) {}. The compiler generates constructor, accessors, equals, hashCode, and toString. "
                "Records are great for DTOs. Your current project uses classic DTO classes with getters/"
                "setters, which is also fine; records are a modern alternative you can mention.",
            ),
            (
                "Q66. What are sealed classes?",
                "A sealed class/interface restricts which classes can extend/implement it. This models "
                "closed hierarchies, for example a result that can only be Success or Failure. Useful to "
                "know conceptually for junior interviews.",
            ),
            (
                "Q67. What are virtual threads (Java 21)?",
                "Virtual threads are lightweight threads introduced as a stable feature in Java 21. They "
                "help servers handle many concurrent blocking tasks with less memory than platform threads. "
                "You can mention: my project runs on Java 21, so virtual threads are available in the "
                "platform, even if the current app uses the default Spring Boot thread model.",
            ),
            (
                "Q68. Switch expressions and pattern matching (high level)?",
                "Modern Java switch can be an expression that returns a value, and pattern matching makes "
                "type checks cleaner. You do not need deep details, but know that Java syntax has evolved "
                "beyond old switch statements. ApplicationStatus in your project is an enum, which works "
                "well with switch if you later map statuses to messages.",
            ),
            (
                "Q69. What are enums? Why use them in this project?",
                "An enum is a special class for a fixed set of constants. ApplicationStatus, InterviewType, "
                "and InterviewResult are enums. They are type-safe: you cannot pass a random string like "
                "\"foo\" as a status without conversion. Enums can have fields/methods. In APIs, invalid "
                "enum values typically fail validation/conversion and return 400.",
            ),
        ],
    ),
    (
        "SECTION M: OOP design applied to this project",
        [
            (
                "Q70. How does Core Java appear in User.java?",
                "User is a class (blueprint). Each registered person is an object. Fields are private "
                "(encapsulation). Getters/setters provide controlled access. Instant createdAt is set in "
                "@PrePersist if null. This is plain Java + JPA annotations.",
            ),
            (
                "Q71. Why are services classes, not static methods everywhere?",
                "Services hold dependencies (repositories, password encoder) as instance fields and are "
                "managed by Spring as beans. Instance methods can use those dependencies. Static utilities "
                "are only for stateless helpers like SecurityUtils. This is OOP + dependency injection.",
            ),
            (
                "Q72. Why DTOs instead of exposing entities?",
                "From Core Java view, a DTO is just a simple class for data transfer. ApplicationRequest "
                "validates incoming JSON fields. ApplicationResponse controls what the client sees. This "
                "protects internal entity structure and avoids leaking fields like passwordHash.",
            ),
            (
                "Q73. How would you explain collections usage in list/search APIs?",
                "The repository returns a Page of JobApplication objects. The service maps them to "
                "ApplicationResponse and wraps them in PageResponse. Internally this uses List-like "
                "collections of results plus pagination metadata (page, size, total). Interviewers like "
                "when you connect List/Map knowledge to real API responses.",
            ),
            (
                "Q74. Is immutability used in this project?",
                "Partially. Strings are immutable. JWT payload is created and signed, then the token string "
                "is not meant to be edited. Entities themselves are mutable JavaBeans because JPA commonly "
                "uses setters. You can say: I understand immutability; entities are mutable for ORM mapping, "
                "while tokens and many value objects should be treated as immutable.",
            ),
        ],
    ),
    (
        "SECTION N: Common coding / trap questions",
        [
            (
                "Q75. Can we override static methods?",
                "No. Static methods are hidden, not overridden. If a subclass defines the same static "
                "method, it is method hiding. Which one is called depends on the compile-time reference "
                "type, not runtime object type.",
            ),
            (
                "Q76. Can a constructor be private?",
                "Yes. Private constructors are used in Singleton and utility classes to prevent object "
                "creation from outside. SecurityUtils has a private constructor so nobody instantiates the "
                "utility class.",
            ),
            (
                "Q77. What happens if we do not override hashCode when using objects as HashMap keys?",
                "If equals is overridden but hashCode is not, two logically equal objects may go to "
                "different buckets. Then HashMap lookup can fail even though equals says they are equal. "
                "Always override both together.",
            ),
            (
                "Q78. Difference between final, finally, and finalize?",
                "final is a keyword for constants/non-overridable/non-extendable. finally is a block that "
                "runs after try/catch. finalize() was a deprecated Object method called before GC; do not "
                "use it. Modern code uses try-with-resources instead of finalize cleanup.",
            ),
            (
                "Q79. What is serialization?",
                "Serialization converts an object to a byte stream so it can be stored or sent over a "
                "network. Deserialization rebuilds the object. The class implements Serializable. "
                "transient fields are skipped. In REST APIs you usually serialize Java objects to JSON "
                "with Jackson, which is what Spring Boot does for request/response bodies.",
            ),
            (
                "Q80. What is the difference between ArrayList and Vector?",
                "Both are resizable lists. Vector is synchronized (legacy). ArrayList is not synchronized "
                "and is the default. If you need a thread-safe list, prefer concurrent collections rather "
                "than Vector in new code.",
            ),
        ],
    ),
    (
        "SECTION O: Behavioral + junior-level closing questions",
        [
            (
                "Q81. How do you keep Core Java knowledge sharp while working on Spring projects?",
                "I revise OOP, collections, exceptions, and streams weekly, then map them to project code. "
                "For example, when I write a repository Optional return, I also know how Optional works. "
                "When I write a dashboard stream pipeline, I can explain map/limit/collect. This shows I "
                "am not only copying Spring annotations.",
            ),
            (
                "Q82. What Core Java topics are enough for a junior Java developer interview?",
                "Must: OOP, == vs equals, String, collections (List/Set/Map), HashMap basics, exceptions, "
                "interfaces vs abstract class, static/final, Java 8 lambdas/streams/Optional. Good to know: "
                "threads basics, HashMap internals, JVM heap/stack, Java 21 records/virtual threads at a "
                "high level. Deep GC tuning is usually not required for junior roles.",
            ),
            (
                "Q83. Give a 45-second Core Java self introduction.",
                "I am a Java developer comfortable with Core Java and Spring Boot. I understand OOP, "
                "collections, exception handling, and Java 8+ features like streams and Optional. In my "
                "Job Application Tracker project I used Java 21, enums for status workflow, DTOs for API "
                "contracts, custom exceptions with global handling, and Optional repository lookups. I can "
                "explain both the language basics and how they are applied in a real REST API.",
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
            "Java Core Interview Q&A - Junior Java / Spring Boot",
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
        self.ln(30)
        self.set_font("Helvetica", "B", 24)
        self.set_text_color(20, 40, 80)
        self.multi_cell(
            0, 11, "Java Core", align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT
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
            "Detailed Core Java Q&A for junior Java developer interviews.\n"
            "Aligned with the current scenario: Java 21 + Spring Boot portfolio project.",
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
            "- Java fundamentals, JVM, JDK, JRE\n"
            "- OOP, keywords, Strings\n"
            "- Collections, Generics, Exceptions\n"
            "- Multithreading, memory, GC\n"
            "- Java 8+ and Java 21 features\n"
            "- How Core Java maps to your project\n"
            "- Trap questions and a ready 45-second pitch",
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
        "For every Core Java topic, add one sentence from your project.",
        "Prioritize OOP, collections, exceptions, and Java 8 streams/Optional.",
        "If stuck, give definition + example + why it matters.",
        "Do not memorize blindly; interviewers ask follow-up 'why' questions.",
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
        "OOP four pillars with examples",
        "Interface vs abstract class",
        "== vs equals, String immutability and pool",
        "ArrayList vs LinkedList, HashMap vs HashSet",
        "HashMap internal working at junior level",
        "Checked vs unchecked exceptions",
        "throw vs throws, custom exception idea",
        "Thread vs process, synchronized, deadlock",
        "Heap vs stack, what GC does",
        "Lambda, Stream map/filter/collect, Optional",
        "Enum usage (ApplicationStatus)",
        "Connect Core Java to your Job Tracker project",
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
        "- Job-Application-Tracker-Documentation.pdf\n"
        "- Job-Application-Tracker-Interview-QA.pdf\n"
        "This PDF focuses on Core Java for the same junior interview scenario.",
        new_x=XPos.LMARGIN,
        new_y=YPos.NEXT,
    )

    pdf.output(OUT)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    build()
