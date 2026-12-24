\# Section B – Technical Scenario Answers



\## Q4. Preventing Incorrect Multi-Agent Approval



I would introduce independent validation checks before accepting an AI agent's approval. These checks would include API contract validation, security policies, database constraints, schema validation, static analysis, and business rules. Each agent's output should be treated as a proposal rather than automatically trusted. A deterministic validation layer should verify that all required conditions are satisfied before approval. I would also maintain logs of agent decisions and validation results to support debugging and auditing.



\## Q5. Node.js Application Crash Under Load



I would investigate socket saturation, pending requests, event-loop delays, memory consumption, garbage collection, and retained references. Low-concurrency UI tests may not expose these problems because they use shorter sessions and fewer simultaneous connections. I would introduce load and soak testing with realistic concurrency. Heap snapshots, event-loop monitoring, socket metrics, and memory profiling would help identify the root cause. I would also check whether asynchronous operations are properly closed and whether resources are released after requests complete.



\## Q6. Preventing Multi-Tenant Data Injection



I would use parameterized queries or a secure ORM instead of constructing SQL queries from user input. Tenant identity should come from verified authentication context rather than a request parameter supplied by the client. Every database operation should enforce tenant-level filtering. I would validate request schemas, reject unexpected fields, and test access attempts across different tenants. These controls help prevent injection vulnerabilities and unauthorized access to another customer's information.



\## Q7. Reducing Flaky End-to-End Tests



Fixed sleeps are unreliable because shared CI runners experience CPU contention, network latency, garbage collection, and scheduling delays. I would replace fixed waits with condition-based synchronization. In Playwright, I would use `waitForFunction`, `waitForResponse`, and locator assertions to wait for observable application states. I would also capture browser traces, screenshots, and console errors when failures occur. This makes tests more stable and easier to diagnose.



\## Q8. Diagnosing Connection Pool and Thread Exhaustion



I would compare database connection-pool metrics with application thread metrics. Important measurements include active and idle connections, pending requests, connection acquisition time, query latency, timeouts, and thread states. Database lock waits and long-running transactions can indicate database contention, while blocked application threads and growing request queues may indicate thread exhaustion. I would inspect thread dumps, database activity, and transaction duration to identify the actual bottleneck before changing pool sizes.



\## Q9. Detecting a CSS Layout Failure



Functional tests may pass even when the rendered interface is broken. I would add visual regression checks, screenshot comparisons, viewport and document-dimension checks, and assertions for important visible components. I would also monitor browser console errors, failed stylesheets, missing assets, and JavaScript exceptions. A blank-screen detector and layout-stability checks can identify rendering problems that ordinary API and functional tests miss.



\## Q10. Controlling an Autonomous AI Agent Loop



I would run the agent inside a restricted execution environment with CPU, memory, time, and filesystem limits. Code changes should be isolated in temporary branches or pull requests, with human approval required before merging or deployment. I would limit retries, API calls, branch creation, and execution time. Monitoring should track repeated prompts, token usage, test retries, execution duration, and unusual code changes. A circuit breaker should stop the agent when it exceeds defined safety limits.



\## Q11. Selecting Regression Tests Using AST and Dependency Analysis



I would use Abstract Syntax Tree analysis to identify changed functions, classes, modules, interfaces, and database operations. A dependency graph would then identify callers and downstream components affected by those changes. Tests should include directly affected unit tests, API contract tests, and relevant integration tests. Critical security workflows and shared components should always receive regression coverage. If dependency information is incomplete or the impact is uncertain, I would execute the broader regression suite.



\## Q12. Designing Self-Healing Locators



I would use a confidence-based locator strategy instead of depending on dynamic IDs or CSS classes. The scoring model could consider accessible role and name (30%), DOM relationships (25%), metadata similarity (20%), neighboring elements (15%), and element state (10%). A replacement locator should be accepted only when its confidence exceeds a defined threshold and its semantic purpose matches the original target. Destructive actions should require additional validation or human approval.



\## Q13. Securing an MCP Log Retrieval Tool



I would configure the MCP tool with read-only access to an approved log directory, such as `/var/app/logs`. It should allow only specific log files and limit the number of returned lines, for example, to 150. Shell commands, command chaining, pipes, subshells, file writes, and directory traversal should be prohibited. Input paths must be validated against the permitted directory. All retrieval requests should be audited, and access should follow least-privilege principles.



\## Q14. Designing a Scalable Log Ingestion Pipeline



I would use an ingestion gateway to receive logs and a message broker such as Kafka or RabbitMQ to buffer incoming events. Worker services would process logs with bounded concurrency and apply validation, filtering, and metadata extraction. Large log files could be stored in object storage, while searchable metadata remains in a database. Backpressure, rate limits, token budgets, and dead-letter queues would help manage traffic spikes and failed processing tasks.



\## Q15. Debugging a Distributed Transaction Failure



I would trace the transaction using a shared trace ID or correlation ID across all services. I would inspect the sequence of spans, latency, exceptions, retries, database queries, and lock waits to identify the first failing component. I would also examine transaction isolation levels and concurrent operations. Once the failure is understood, I would create a reproducible test under controlled concurrency and verify that the fix preserves data consistency.



\## Q16. Improving an AI Prompt for Parsing Complex Logs



Repeatedly correcting a regular-expression-based prompt can increase complexity and make the result unreliable. For nested JSON and multiline logs, I would prefer a streaming parser or balanced-bracket scanner over a single regular expression. The parser should handle timestamps, arrays, escaped quotes, Unicode characters, nested objects, and malformed input. I would create test cases for each condition and validate the parsed output against an expected structure. This approach is easier to maintain and more reliable for complex log formats.



\## Q17. Allocating Testing Effort for a Sensitive Application



I would distribute testing effort according to application risk. A possible allocation is Unit Testing 25%, Application Security 25%, API Testing 20%, Load Testing 15%, Contract Testing 10%, and Visual Testing 5%. Security and privacy checks should receive strong attention. I would use synthetic or properly de-identified test data and verify access controls, encryption, audit logging, and data handling requirements. The allocation should be adjusted based on actual risk and production usage.



\## Q18. Testing OpenAPI Schema Boundaries



I would create negative and boundary tests for missing fields, null values, empty strings, minimum and maximum values, overflow, invalid enums, unexpected fields, nested objects, and oversized payloads. I would verify that the backend enforces the OpenAPI contract instead of relying only on frontend validation. Fuzz testing can identify unexpected input combinations. I would also check recursion limits, error response consistency, and whether invalid requests are rejected safely without exposing internal details.



\## Q19. Building a Go/No-Go Release Decision



I would use a deterministic release-gating process. A release should require successful critical integration tests, adequate test coverage, passing security scans, and no unresolved critical or high-severity defects. The process should also verify deployment readiness, monitoring, and rollback capability. A rules engine can evaluate these conditions consistently and produce an auditable decision. AI-generated recommendations may support the review, but release approval should depend on measurable engineering criteria.



\## Q20. Using Observability to Improve Testing



I would connect test execution with observability data using OpenTelemetry, application logs, metrics, and distributed traces. This would help identify high-latency services, frequently failing endpoints, and important user workflows that need additional coverage. I would prioritize tests based on production risk and failure patterns. Controlled chaos testing in staging can validate recovery from dependency failures, but it should use safety limits and isolated test data. Observability should guide testing improvements rather than replace deterministic assertions.


## Behavioural & Fit Evaluation

### Situation A – The Undocumented Legacy Crash
Selected Option: i

### Situation B – Autonomous AI Agent Alignment Conflicts
Selected Option: i

### Situation C – Technical Ambiguity vs. Speed to Market
Selected Option: ii

### Situation D – The Code-Coverage Metric Divergence
Selected Option: i

# Q21. Professional Technical Article

# Architectural Chaos: Engineering Asynchronous Network Interception and Fault-Injection Frameworks inside Playwright CI/CD Pipelines
