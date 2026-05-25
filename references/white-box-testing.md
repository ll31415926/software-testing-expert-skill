# White-Box Testing Detailed Methodology

## Table of Contents
1. [Overview](#overview)
2. [Unit Testing](#unit-testing)
3. [Integration Testing](#integration-testing)
4. [Coverage Standards](#coverage-standards)
5. [Test Design Techniques](#test-design-techniques)
6. [Language-Specific Test Framework Reference](#language-specific-test-framework-reference)

---

## Overview

White-box testing (also known as structural testing, glass-box testing, or logic-driven testing) is a method of designing test cases based on the internal structure and implementation details of the software under test. Testers need to understand the code's logical structure, control flow, and data flow.

Core values of white-box testing:
- Discover hidden defects in code (dead code, logic errors, boundary issues)
- Verify the correctness of code logic
- Provide quantifiable code coverage metrics
- Provide a safety net for refactoring

---

## Unit Testing

### Design Principles

**FIRST Principles**:
- **F**ast: Unit tests must execute quickly (millisecond-level)
- **I**ndependent: Tests must not have dependencies on each other
- **R**epeatable: Can be repeated in any environment
- **S**elf-validating: Test results are clear (pass/fail), no manual judgment required
- **T**imely: Test code should be written before or alongside production code

**AAA Pattern** (Arrange-Act-Assert):
```
Arrange: Prepare test data and environment
Act: Execute the method under test
Assert: Verify whether the result matches expectations
```

### Test Case Design Methods

#### 1. Statement Coverage
Ensure every executable statement is executed at least once. This is the weakest coverage standard.

```
Example code:
function discount(price, isVip) {
  let result = price;                    // Statement 1
  if (isVip) {                           // Statement 2
    result = price * 0.8;                // Statement 3
  }
  return result;                         // Statement 4
}

Statement coverage test case:
- Input: price=100, isVip=true -> Covers statements 1,2,3,4 (100% statement coverage)
- Note: Using only isVip=false cannot cover statement 3
```

#### 2. Branch/Decision Coverage
Ensure every possible outcome (True/False) of each decision is executed at least once.

```
Branch coverage test cases (same example above):
- Input: price=100, isVip=true  -> Covers if branch (True)
- Input: price=100, isVip=false -> Covers else branch (False)
-> 100% branch coverage
```

#### 3. Condition Coverage
Ensure every possible outcome of each condition is executed at least once.

```
Example code:
function check(age, hasLicense) {
  if (age >= 18 && hasLicense) {   // Two conditions
    return "Can drive";
  }
  return "Cannot drive";
}

Condition coverage test cases:
- age=20, hasLicense=true  -> age>=18=True, hasLicense=True
- age=16, hasLicense=false -> age>=18=False, hasLicense=False
-> True/False of each condition is covered
```

#### 4. Path Coverage
Ensure all possible execution paths in the program are executed at least once. This is the strongest coverage standard.

```
Path coverage test cases (same check function above):
- age=20, hasLicense=true  -> Path: True && True -> True
- age=20, hasLicense=false -> Path: True && False -> False
- age=16, hasLicense=true  -> Path: False && True -> False (short-circuit)
- age=16, hasLicense=false -> Path: False && False -> False (short-circuit)
-> Covers all 4 paths
```

#### 5. Boundary Value Analysis
Design test cases targeting boundary conditions of inputs.

```
Boundary value rules:
- For range [a, b], test: a-1, a, a+1, b-1, b, b+1
- For integer n, test: MIN-1, MIN, MIN+1, MAX-1, MAX, MAX+1
- For strings, test: empty, 1 character, max length-1, max length, max length+1
- For collections, test: empty, 1 element, max capacity-1, max capacity, max capacity+1
```

### Mock and Stub Strategies

```
When to use Mocks:
- External service calls (APIs, databases, message queues)
- Time dependencies (current time, timers)
- Random number generation
- File system operations
- Network requests

Mock principles:
1. Only mock direct dependencies, not transitive dependencies
2. Mock behavior should closely resemble real behavior
3. Avoid over-mocking which makes tests meaningless
4. Verify mocks moderately (only verify critical interactions)
```

---

## Integration Testing

### Integration Strategies

#### Top-Down
```
Advantages: Verify main control and decision points early
Disadvantages: Requires many Stubs when lower-level modules are incomplete
Best for: Systems where control flow is important

Execution order:
Level 1: Main module + Stub(sub-modules)
Level 2: Main module + Real sub-module 1 + Stub(remaining)
Level 3: Gradually replace Stubs with real modules
...
```

#### Bottom-Up
```
Advantages: Lower-level modules verified first, no Stubs needed
Disadvantages: Requires Drivers to drive lower-level modules
Best for: Systems with stable lower-level modules, core logic at the bottom

Execution order:
Level 1: Lower-level modules + Driver
Level 2: Lower-level modules + Upper-level modules + Driver
...
```

#### Sandwich Integration
```
Combines top-down and bottom-up:
- Top-level modules integrated top-down
- Bottom-level modules integrated bottom-up
- Middle layer integrated when both ends converge
Best for: Large systems
```

### API Integration Testing Key Points

```
1. Request verification:
   - Is the HTTP method correct
   - Does the URL path match
   - Are request headers complete (Content-Type, Authorization, etc.)
   - Is the request body format correct

2. Response verification:
   - Does the status code conform to API specification
   - Does the response body structure match the Schema
   - Is the response time within acceptable range
   - Are pagination parameters correct

3. Data consistency verification:
   - Is read-after-write consistent
   - Are concurrent writes handled correctly
   - Does transaction rollback take effect

4. Error handling verification:
   - Invalid parameters return 4xx
   - Server errors return 5xx
   - Is the error response format consistent
   - Is error information secure (no internal details leaked)
```

---

## Coverage Standards

### Industry-Recommended Coverage Targets

| Project Type | Line Coverage | Branch Coverage | Notes |
|-------------|--------------|----------------|-------|
| Core Financial Systems | >=90% | >=85% | High risk, requires high coverage |
| General Business Systems | >=80% | >=70% | Medium risk |
| Internal Tools | >=70% | >=60% | Low risk |
| Prototype/MVP | >=50% | >=40% | Rapid iteration phase |

### Coverage Metrics Interpretation

```
Coverage != Quality:
- 100% coverage does not mean no bugs
- Coverage only measures "whether executed", not "whether verified"
- High coverage + weak assertions = false sense of security

Characteristics of effective coverage:
- Every test has meaningful assertions
- Boundary values and error paths are covered
- Mock behavior is consistent with real implementation
- Test names clearly express verification intent
```

---

## Test Design Techniques

### Equivalence Partitioning

```
Steps:
1. Identify equivalence classes for input conditions
2. Assign a unique ID to each equivalence class
3. Design test cases to cover all valid equivalence classes
4. Design test cases to cover all invalid equivalence classes

Example - User age input (18-65):
Valid equivalence class: 18 <= age <= 65
Invalid equivalence classes: age < 18, age > 65, non-numeric, null

Test cases:
- age=30 (valid)
- age=17 (invalid - below lower bound)
- age=66 (invalid - above upper bound)
- age="abc" (invalid - type error)
- age=null (invalid - null value)
```

### Cause-Effect Graphing

```
Applicable for multi-condition combination scenarios:
1. Identify all causes (input conditions) and effects (output actions)
2. Draw cause-effect diagram
3. Convert to decision table
4. Derive test cases from decision table

Constraint relationships:
- E (Exclusive): Two causes cannot both be 1
- I (Inclusive): At least one cause must be 1
- O (Only one): Exactly one cause is 1
- R (Requires): When one is 1, the other must be 1
- M (Masks): When one is 1, the other is forced to 0
```

### Orthogonal Array Testing

```
When there are too many combinations, use orthogonal arrays to reduce test cases:
1. Identify factors (variables) and levels (values)
2. Select an appropriate orthogonal array
3. Map factors to the orthogonal array
4. Supplement important combinations

Example - 3 factors, 2 levels:
Full combination: 2^3 = 8 test cases
Orthogonal array L4(2^3): 4 test cases (covers all pairwise combinations)
```

---

## Language-Specific Test Framework Reference

### JavaScript/TypeScript

```
Jest configuration key points:
- preset: ts-jest (TypeScript projects)
- collectCoverageFrom: Specify coverage collection scope
- coverageThreshold: Set coverage thresholds
- setupFiles: Test environment initialization

Vitest configuration key points:
- Compatible with Jest API
- Native ESM support
- Faster execution speed
- HMR integration

Test file organization:
src/
  ├── __tests__/
  │   ├── unit/
  │   │   ├── utils.test.ts
  │   │   └── services.test.ts
  │   └── integration/
  │       └── api.test.ts
  └── ...
```

### Python

```
pytest configuration key points:
- pytest.ini / pyproject.toml configuration
- conftest.py: Shared fixtures
- markers: Custom markers (@pytest.mark.slow)

Directory structure:
tests/
  ├── unit/
  │   ├── test_models.py
  │   └── test_services.py
  ├── integration/
  │   └── test_api.py
  ├── conftest.py
  └── pytest.ini

Coverage command:
pytest --cov=src --cov-report=html --cov-report=term-missing
```

### Java

```
JUnit 5 configuration key points:
- @Test, @ParameterizedTest, @Nested
- @BeforeEach, @AfterEach
- Assertions.assertEquals, assertThrows

Maven configuration:
- maven-surefire-plugin (unit tests)
- maven-failsafe-plugin (integration tests)
- jacoco-maven-plugin (coverage)

Directory structure:
src/
  ├── test/
  │   ├── java/
  │   │   └── com/example/
  │   │       ├── unit/
  │   │       └── integration/
  │   └── resources/
  └── ...
```

### Go

```
Go testing conventions:
- File naming: xxx_test.go
- Function naming: TestXxx(t *testing.T)
- Benchmarks: BenchmarkXxx(b *testing.B)
- Examples: ExampleXxx()

Test commands:
go test ./... -v -cover -coverprofile=coverage.out
go tool cover -html=coverage.out

Common helper libraries:
- testify: Assertions and mocks
- gomock: Interface mocks
- testify/suite: Test suites
```

### Rust

```
Rust testing conventions:
- Unit tests: #[cfg(test)] mod tests { }
- Integration tests: tests/ directory
- Doc tests: /// ``` code blocks

Test commands:
cargo test --all
cargo test -- --nocapture (show output)
cargo tarpaulin (coverage)

Attribute markers:
#[test] - Mark test function
#[should_panic] - Expect panic
#[ignore] - Skip test
```
