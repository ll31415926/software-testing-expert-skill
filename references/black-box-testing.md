# Black-Box Testing Detailed Methodology

## Table of Contents
1. [Overview](#overview)
2. [Functional Testing](#functional-testing)
3. [System Testing](#system-testing)
4. [Acceptance Testing](#acceptance-testing)
5. [Test Case Design Techniques](#test-case-design-techniques)
6. [API Testing Specification](#api-testing-specification)

---

## Overview

Black-box testing (also known as functional testing or behavioral testing) is a testing method that verifies system behavior based solely on requirements specifications and user expectations, without knowledge of the system's internal structure and implementation details.

Core questions addressed by black-box testing:
- What does the system do? (Functional correctness)
- Does the system meet user requirements? (Requirement conformance)
- How does the system perform under different conditions? (Robustness)
- Can users use it smoothly? (Usability)

---

## Functional Testing

### Functional Testing Process

```
1. Requirements Analysis
   |
2. Functional Decomposition (break large features into testable functional points)
   |
3. Test Case Design
   |
4. Test Case Review
   |
5. Test Execution
   |
6. Defect Reporting
   |
7. Regression Verification
```

### Feature Point Extraction Methods

```
Source 1: Requirements Documents/PRD
- Extract all feature descriptions
- Identify relationships and dependencies between features
- Mark priorities

Source 2: API Documentation/Swagger
- Extract all endpoints
- Identify parameters and constraints
- Understand business semantics

Source 3: Route Definitions
- Extract all routes
- Identify pages and interactions
- Understand user flows

Source 4: Data Models
- Extract entities and relationships
- Identify CRUD operations
- Understand business rules
```

### Functional Testing Matrix

Establish a test matrix for each functional point. Structure each feature as a record with the following fields and embed its scenarios as structured JSON in the corresponding phase output file (never output YAML):

| Field | Description |
|-------|-------------|
| `feature_name` | Human-readable feature name |
| `feature_id` | Unique ID, e.g. `FT-MODULE-NNN` |
| `priority` | P0 / P1 / P2 / P3 |
| `test_scenarios` | List of scenarios, each containing `name`, `type` (positive/negative/boundary), `preconditions`, `steps[]`, `expected_result` |

**Example — User Registration (FT-USER-001, P0) written as a structured JSON record:**

```json
{
  "feature_name": "User Registration",
  "feature_id": "FT-USER-001",
  "priority": "P0",
  "test_scenarios": [
    {
      "scenario": "Normal registration flow",
      "type": "positive",
      "preconditions": [],
      "steps": [
        "Open registration page",
        "Enter valid username",
        "Enter valid email",
        "Enter compliant password",
        "Click register button"
      ],
      "expected_result": "Registration successful, redirect to homepage, receive verification email"
    },
    {
      "scenario": "Duplicate username registration",
      "type": "negative",
      "preconditions": ["Username already exists"],
      "steps": [
        "Enter existing username",
        "Fill in other valid information",
        "Click register"
      ],
      "expected_result": "Prompt that username already exists, registration fails"
    },
    {
      "scenario": "Insufficient password strength",
      "type": "boundary",
      "preconditions": [],
      "steps": [
        "Enter valid username and email",
        "Enter weak password (e.g. '123')",
        "Click register"
      ],
      "expected_result": "Prompt that password strength is insufficient, show password requirements"
    },
    {
      "scenario": "Required field empty",
      "type": "negative",
      "preconditions": [],
      "steps": [
        "Do not fill in username",
        "Fill in other information",
        "Click register"
      ],
      "expected_result": "Prompt that username is required"
    },
    {
      "scenario": "Invalid email format",
      "type": "negative",
      "preconditions": [],
      "steps": [
        "Enter invalid email format (e.g. 'abc')",
        "Fill in other valid information",
        "Click register"
      ],
      "expected_result": "Prompt that email format is invalid"
    }
  ]
}
```

---

## System Testing

### End-to-End Testing (E2E Testing)

```
End-to-end testing verifies complete user journeys:

User journey example - E-commerce shopping flow:
1. User browses product list
2. Select product to view details
3. Add to shopping cart
4. Continue browsing or proceed to checkout
5. Fill in shipping address
6. Select payment method
7. Complete payment
8. View order status
9. Confirm receipt
10. Review product

Each step needs verification:
- Page navigates correctly
- Data is passed correctly
- State is updated correctly
- UI displays correctly
```

### User Interface Testing

```
UI Testing Checklist:

Layout and Style:
[ ] Page layout matches design mockups
[ ] Responsive layout works at different screen sizes
[ ] Fonts, colors, spacing conform to design specifications
[ ] Images/icons load and display correctly
[ ] Animations are smooth without lag

Interaction Behavior:
[ ] Button click responses are correct
[ ] Form input and validation work properly
[ ] Dropdown menus/selectors function correctly
[ ] Modals/popups behave correctly
[ ] Pagination/scroll loading works properly
[ ] Breadcrumb navigation is correct

Accessibility:
[ ] Full keyboard operability
[ ] Screen reader compatibility
[ ] Color contrast meets standards (WCAG 2.1 AA level)
[ ] ARIA labels are correct
[ ] Focus order is logical
```

### Installation/Deployment Testing

```
Deployment test scenarios:

Fresh Installation:
[ ] Installation process has no errors
[ ] Service starts normally after installation
[ ] Default configuration works properly
[ ] Log output is normal

Upgrade Installation:
[ ] No data loss when upgrading from previous version
[ ] Configuration files are migrated correctly
[ ] New features are available
[ ] Old features are not affected

Uninstallation:
[ ] Uninstallation process has no errors
[ ] Residual files are cleaned up
[ ] Data is handled correctly per policy (retain/delete)

Rollback:
[ ] Rollback to previous version succeeds
[ ] Data consistency is maintained
[ ] Service recovers normally
```

---

## Acceptance Testing

### User Acceptance Testing (UAT)

```
UAT execution process:
1. Prepare acceptance test plan
2. Identify key business scenarios
3. Write acceptance test cases (using business language)
4. Prepare test data (close to real business data)
5. Execute acceptance testing
6. Record results and feedback
7. Issue acceptance conclusion

Acceptance criteria template:
- Functional acceptance: All P0/P1 features work normally
- Performance acceptance: Response times meet SLA
- Security acceptance: No critical/severe security vulnerabilities
- Compatibility acceptance: Supports agreed browsers/devices
- User experience: No obvious UX issues
```

### Alpha/Beta Testing

```
Alpha Testing:
- Executed by internal users in development environment
- Focus on feature completeness and stability
- Collect early feedback for improvement

Beta Testing:
- Executed by external users in real environment
- Focus on user experience and compatibility
- Collect issues under real-world scenarios
```

---

## Test Case Design Techniques

### Scenario-Based Testing

```
Scenario-based testing designs test cases based on business processes:

Basic Flow:
The path where the user normally completes the operation

Alternative Flow:
Branches or exception handling within the basic flow

Example - ATM Withdrawal:
Basic flow: Insert card -> Enter PIN -> Select withdrawal -> Enter amount -> Withdraw -> Take card
Alternative flow 1: Wrong PIN -> Re-enter
Alternative flow 2: Insufficient balance -> Prompt and return
Alternative flow 3: Exceeds per-transaction limit -> Prompt and return
Alternative flow 4: 3 wrong PIN attempts -> Card retained

Generated test scenarios:
Scenario 1: Basic flow -> Successful withdrawal
Scenario 2: Basic flow + Alternative flow 1 -> Wrong PIN then retry succeeds
Scenario 3: Basic flow + Alternative flow 2 -> Insufficient balance
Scenario 4: Basic flow + Alternative flow 3 -> Exceeds limit
Scenario 5: Basic flow + Alternative flow 4 -> 3 consecutive wrong PINs
```

### Decision Table Testing

```
Applicable for multi-condition combination scenarios:

Example - Order discount decision:
Conditions:
- C1: Membership level >= Gold
- C2: Order amount >= 500
- C3: Using coupon

Rule table:
| Rule | C1 | C2 | C3 | Discount |
|------|----|----|----|---------|
| R1   | Y  | Y  | Y  | 30%     |
| R2   | Y  | Y  | N  | 25%     |
| R3   | Y  | N  | Y  | 20%     |
| R4   | Y  | N  | N  | 15%     |
| R5   | N  | Y  | Y  | 15%     |
| R6   | N  | Y  | N  | 10%     |
| R7   | N  | N  | Y  | 5%      |
| R8   | N  | N  | N  | 0%      |

Each rule corresponds to one test case
```

### State Transition Testing

```
Applicable for state machine-type systems:

Example - Order states:
[Pending Payment] --pay--> [Paid] --ship--> [Shipped] --receive--> [Completed]
    |                       |                     |
    |---cancel--> [Cancelled] |---refund--> [Refunding] |---return--> [Returning]

Test cases:
- Forward transition: Pending Payment -> Paid -> Shipped -> Completed
- Reverse transition: Paid -> Refunding -> Refunded
- Invalid transition: Pending Payment -> Shipped (not allowed)
- Cyclic transition: Returning -> Refunded -> Closed
```

---

## API Testing Specification

### RESTful API Testing

```
HTTP Method Test Matrix:

GET:
[ ] Normal resource list retrieval
[ ] Single resource retrieval
[ ] Filter/sort/pagination parameters
[ ] Non-existent resource ID returns 404
[ ] Unauthorized access returns 403

POST:
[ ] Normal resource creation
[ ] Missing required fields returns 400
[ ] Field type errors return 400
[ ] Duplicate creation returns 409
[ ] Unauthorized creation returns 403

PUT:
[ ] Normal resource update
[ ] Partial update (if PATCH is supported)
[ ] Update non-existent resource returns 404
[ ] Unauthorized update returns 403

DELETE:
[ ] Normal resource deletion
[ ] Delete non-existent resource returns 404
[ ] Unauthorized deletion returns 403
[ ] Deleted resource cannot be retrieved again
```

### Response Verification

```
Status code verification:
- 200 OK: Successful request
- 201 Created: Resource created successfully
- 204 No Content: Successful but no response body
- 400 Bad Request: Request parameter error
- 401 Unauthorized: Not authenticated
- 403 Forbidden: No permission
- 404 Not Found: Resource does not exist
- 409 Conflict: Resource conflict
- 422 Unprocessable Entity: Semantic error
- 500 Internal Server Error: Server error

Response body verification:
- JSON Schema structure validation
- Field type and format validation
- Pagination metadata validation
- Error response format consistency
- Sensitive data masking verification
```
