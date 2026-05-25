# Test Case Standard Template

> This template defines the standard format for writing test cases in the Software Testing Expert SKILL.
> **IMPORTANT**: All test cases MUST be persisted as JSON objects embedded in the `findings` or `test_suites` arrays of the corresponding phase's output file. NEVER output bare YAML text — YAML indentation is incompatible with JSON parsing downstream.

---

## Unit Test Case Template

```json
{
  "case_id": "UT-[ModuleAbbr]-[Number]",
  "case_name": "[Verb + Object Under Test + Test Scenario]",
  "module": "[Module under test name]",
  "method": "[Method under test name]",
  "test_type": "normal | boundary | exception | null | concurrency",
  "priority": "P0 | P1 | P2 | P3",
  "preconditions": ["[Condition 1]", "[Condition 2]"],
  "input_data": {
    "Parameter1": "[Value]",
    "Parameter2": "[Value]"
  },
  "expected_result": {
    "return_value": "[Expected return value]",
    "side_effects": "[Expected state changes]",
    "exception": "[Expected thrown exception, or null]"
  },
  "actual_result": "[To be filled after test execution]",
  "status": "PASS | FAIL | BLOCK | SKIP",
  "execution_time_ms": 0,
  "notes": "[Additional notes]"
}
```

## Integration Test Case Template

```json
{
  "case_id": "IT-[IntegrationPoint]-[Number]",
  "case_name": "[Describe integration test scenario]",
  "integration_point": "[Interface between modules / Service call being tested]",
  "test_type": "normal | error | timeout | retry | data_consistency",
  "priority": "P0 | P1 | P2 | P3",
  "preconditions": ["[Dependent service status]", "[Test data preparation]"],
  "test_steps": [
    "[Step 1: Initiate request/call]",
    "[Step 2: Verify intermediate state]",
    "[Step 3: Verify final result]"
  ],
  "input_data": {
    "request": "[Request body/parameters]",
    "expected_response": "[Expected response format and content]"
  },
  "expected_result": {
    "status_code": "[HTTP status code, if applicable]",
    "response_body": "[Expected response data]",
    "database": "[Expected data changes]",
    "logs": "[Expected log output]"
  },
  "actual_result": "[To be filled after test execution]",
  "status": "PASS | FAIL | BLOCK | SKIP",
  "execution_time_ms": 0,
  "associated_defect": "[DEF-XXX, or null]",
  "notes": "[Additional notes]"
}
```

## Functional Test Case Template

```json
{
  "case_id": "FT-[FeatureModule]-[Number]",
  "case_name": "[Describe functional test scenario]",
  "feature_module": "[Associated feature module]",
  "test_type": "positive | negative | boundary | edge_case | usability",
  "priority": "P0 | P1 | P2 | P3",
  "preconditions": ["[User status/login status]", "[Data preparation]"],
  "test_steps": [
    "[Operation step 1]",
    "[Operation step 2]",
    "[Operation step 3]"
  ],
  "test_data": {
    "input": "[Specific input data]",
    "expected_output": "[Expected system behavior and output]"
  },
  "expected_result": {
    "ui": "[Expected UI changes]",
    "data": "[Expected data state]",
    "messages": "[Expected prompt messages]"
  },
  "actual_result": "[To be filled after test execution]",
  "status": "PASS | FAIL | BLOCK | SKIP",
  "associated_defect": "[DEF-XXX, or null]",
  "notes": "[Additional notes]"
}
```

## Performance Test Case Template

```json
{
  "case_id": "PT-[Scenario]-[Number]",
  "case_name": "[Describe performance test scenario]",
  "test_type": "load | stress | spike | soak | capacity",
  "target_endpoint": "[API endpoint or business scenario under test]",
  "load_model": {
    "concurrent_users": 0,
    "duration_minutes": 0,
    "ramp_up_strategy": "stepwise | linear | constant",
    "request_interval_ms": 0
  },
  "performance_targets": {
    "p50_response_ms": 0,
    "p90_response_ms": 0,
    "p99_response_ms": 0,
    "error_rate_percent": 0,
    "throughput_tps": 0
  },
  "actual_result": "[To be filled after test execution]",
  "status": "PASS | FAIL | BLOCK | SKIP",
  "notes": "[Additional notes]"
}
```

## Security Test Case Template

```json
{
  "case_id": "ST-[VulnType]-[Number]",
  "case_name": "[Describe security test scenario]",
  "vulnerability_type": "[SQL Injection | XSS | CSRF | IDOR | ...]",
  "owasp_category": "A01 | A02 | ... | A10",
  "severity": "Critical | High | Medium | Low | Info",
  "test_target": {
    "endpoint": "[Target under test]",
    "parameter": "[Parameter under test]"
  },
  "test_steps": [
    "[Step 1: Construct malicious input]",
    "[Step 2: Send request]",
    "[Step 3: Observe response/behavior]"
  ],
  "attack_payloads": ["[Payload 1]", "[Payload 2]"],
  "expected_result": {
    "secure_behavior": "[How the system should defend]",
    "insecure_behavior": "[How the system would respond if vulnerable]"
  },
  "actual_result": "[To be filled after test execution]",
  "vulnerability_present": false,
  "cvs_score": 0.0,
  "poc": "[Proof of concept code/request, or null]",
  "fix_recommendation": "[Specific fix approach]",
  "reference": "[CVE number / OWASP link, or null]",
  "notes": "[Additional notes]"
}
```

## Compatibility Test Case Template

```json
{
  "case_id": "CT-[Platform]-[Number]",
  "case_name": "[Describe compatibility test scenario]",
  "test_dimension": "browser | os | resolution | device | version",
  "test_environment": {
    "platform": "[Browser/OS/Device name]",
    "version": "[Version number]",
    "resolution": "[Width x Height]"
  },
  "test_content": [
    "[Feature point 1]",
    "[Feature point 2]",
    "UI layout",
    "Interaction behavior"
  ],
  "expected_result": ["[Expected behavior per feature point in target environment]"],
  "actual_result": "[To be filled after test execution]",
  "compatibility_status": "COMPATIBLE | PARTIAL | INCOMPATIBLE",
  "incompatibility_details": "[Specific issue description, or null]",
  "notes": "[Additional notes]"
}
```

## Web UI Automation Test Case Template (DrissionPage)

```json
{
  "case_id": "AT-[Module]-[Number]",
  "case_name": "[Describe automation test scenario]",
  "test_type": "navigation | form | crud | search | validation | file | dialog | pagination",
  "page_object": "[Page object class name]",
  "priority": "P0 | P1 | P2 | P3",
  "preconditions": [
    "[User login status]",
    "[Page is open]",
    "[Test data is prepared]"
  ],
  "test_steps": [
    "[DrissionPage operation: e.g., page.ele('#xxx').click()]",
    "[DrissionPage operation: e.g., page.ele('#yyy').input('text')]",
    "[DrissionPage operation: e.g., page.wait.ele_displayed('.result')]"
  ],
  "expected_result": {
    "ui": "[Expected UI changes]",
    "url": "[Expected URL change]",
    "data": "[Expected data state]"
  },
  "actual_result": "[To be filled after test execution]",
  "screenshot": "[Screenshot path, or null]",
  "status": "PASS | FAIL | BLOCK | SKIP",
  "associated_defect": "[DEF-XXX, or null]",
  "execution_time_ms": 0,
  "notes": "[Additional notes]"
}
```
