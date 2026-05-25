# Performance Testing Detailed Methodology

## Table of Contents
1. [Overview](#overview)
2. [Performance Metrics System](#performance-metrics-system)
3. [Load Testing](#load-testing)
4. [Stress Testing](#stress-testing)
5. [Stability Testing](#stability-testing)
6. [Performance Testing Tools](#performance-testing-tools)
7. [Performance Bottleneck Analysis](#performance-bottleneck-analysis)
8. [Performance Optimization Recommendation Framework](#performance-optimization-recommendation-framework)

---

## Overview

Performance testing is the process of verifying a system's response speed, stability, and resource utilization under specific load conditions. Performance testing is not just "running a load test" but a systematic methodology that includes load modeling, scenario design, metrics collection, bottleneck identification, and optimization recommendations.

---

## Performance Metrics System

### Core Metrics

| Metric | English | Meaning | Calculation |
|--------|---------|---------|-------------|
| Response Time | Response Time (RT) | Time from sending request to receiving complete response | Direct measurement |
| Mean Response Time | Mean RT | Arithmetic average of all request response times | Sum(RT) / N |
| P50 Response Time | P50 RT | 50% of requests complete within this time | Percentile statistics |
| P90 Response Time | P90 RT | 90% of requests complete within this time | Percentile statistics |
| P95 Response Time | P95 RT | 95% of requests complete within this time | Percentile statistics |
| P99 Response Time | P99 RT | 99% of requests complete within this time | Percentile statistics |
| Throughput | Throughput (TPS/QPS) | Number of requests processed per unit time | Requests / Time |
| Error Rate | Error Rate | Proportion of failed requests to total requests | Failed / Total x 100% |
| Concurrent Users | Concurrent Users | Number of simultaneously active users | Direct measurement |
| Resource Utilization | Resource Utilization | CPU/Memory/Network/Disk usage percentage | Monitoring tool collection |

### Performance Baseline Reference Values

```
Web application response time standards:
- Excellent: < 200ms
- Good: 200ms - 500ms
- Acceptable: 500ms - 1s
- Needs optimization: 1s - 3s
- Unacceptable: > 3s

API response time standards:
- Simple query: < 100ms
- Complex query: < 500ms
- Write operation: < 200ms
- Batch operation: < 2s

Resource utilization warning thresholds:
- CPU: < 70% normal, 70-85% warning, > 85% critical
- Memory: < 75% normal, 75-85% warning, > 85% critical
- Disk I/O: < 70% normal, 70-85% warning, > 85% critical
- Network: < 50% normal, 50-75% warning, > 75% critical
```

---

## Load Testing

### Load Model Design

```
Step 1: Determine business scenarios
- Identify core business processes
- Determine access ratios for each process
- Estimate daily and peak traffic

Step 2: Build load model
Typical load models:
- Step Load
  10 -> 50 -> 100 -> 200 -> 500 users
  Each level sustained for 5-10 minutes

- Constant Load
  Fixed concurrent users, sustained operation

- Realistic Load
  Simulate traffic variation throughout the day

Step 3: Determine test data volume
- Database pre-fill data volume
- Test parameterized data preparation
- Cache warm-up strategy
```

### Load Test Execution

```
Execution checklist:

Before testing:
[ ] Confirm test environment configuration matches production (or proportionally scaled)
[ ] Confirm test data is ready
[ ] Confirm monitoring tools are deployed
[ ] Confirm network environment is stable
[ ] Execute warm-up requests (eliminate cold start effects)

During testing:
[ ] Real-time monitoring of response time trends
[ ] Real-time monitoring of error rate
[ ] Real-time monitoring of resource utilization
[ ] Record anomalous events (GC, connection timeouts, etc.)
[ ] Do not modify configuration mid-test

After testing:
[ ] Save complete test result data
[ ] Export monitoring metric data
[ ] Record test environment snapshot
[ ] Clean up test data
```

---

## Stress Testing

### Stress Testing Strategy

```
Objective: Find the system's crash point and recovery capability

Progressive load strategy:
1. Start from the peak of load testing
2. Gradually increase load in 10-20% increments
3. Each level sustained for 3-5 minutes
4. Continue until any of the following occurs:
   - Error rate exceeds 5%
   - Response time exceeds 3x SLA
   - System crashes or becomes unresponsive
   - Resources exhausted (OOM, etc.)

Key observation points:
- Inflection point: Load value where performance begins to degrade sharply
- Crash point: Load value where system becomes completely unresponsive
- Recovery point: Load value where system recovers after reducing load
- Degradation behavior: Does the system degrade gracefully under overload
```

### Capacity Testing

```
Objective: Determine the maximum processing capacity of the system while meeting performance requirements

Test dimensions:
1. Maximum concurrent users
2. Maximum TPS/QPS
3. Maximum data volume (database record count)
4. Maximum connections (database connections, HTTP connections)
5. Maximum file processing volume

Capacity planning formula:
System capacity = (Maximum value measured in test x Safety factor)
Safety factor is typically 0.7-0.8
```

---

## Stability Testing

### Soak Testing

```
Objective: Verify system stability over extended operation

Test parameters:
- Duration: Typically 8-72 hours
- Load level: 60-80% of daily peak
- Monitoring focus:
  [ ] Memory usage trend (continuous growth -> memory leak)
  [ ] Response time trend (gradually slowing down)
  [ ] Error rate trend (gradually increasing)
  [ ] Database connection count (continuous growth)
  [ ] Thread/process count (continuous growth)
  [ ] GC frequency and duration (gradually worsening)
  [ ] Log file size (abnormal growth)
  [ ] Disk space (continuously decreasing)

Pass criteria:
- Memory growth < 5%/hour (excluding normal cache growth)
- Response time fluctuation < 10%
- Error rate < 0.1%
- No memory leaks (heap memory can be GC'd)
- No thread leaks
- No connection leaks
```

---

## Performance Testing Tools

### Tool Selection Matrix

| Tool | Type | Use Cases | Language | Features |
|------|------|-----------|----------|----------|
| JMeter | Load testing | Web/API/Database | Java | Rich plugins, GUI operation |
| k6 | Load testing | Web/API | JavaScript | Scriptable, cloud-native |
| Locust | Load testing | Web/API | Python | Code-defined scenarios, distributed |
| Artillery | Load testing | Web/API/WebSocket | YAML | Concise configuration |
| wrk | Benchmarking | HTTP | C | Extremely high performance |
| ab | Benchmarking | HTTP | C | Bundled with Apache |
| Gatling | Load testing | Web/API | Scala | Async high performance |
| Pytest-benchmark | Benchmarking | Python functions | Python | Code-level micro-benchmarking |

### Code-Level Performance Analysis

```
For scenarios where external tools cannot be run, use code-level analysis:

Frontend performance:
- Lighthouse (Chrome DevTools)
- Performance API (window.performance)
- React Profiler (component rendering performance)
- Web Vitals (LCP/FID/CLS)

Backend performance:
- cProfile (Python)
- pprof (Go)
- JProfiler (Java)
- perf (Linux)
- Chrome DevTools Node.js profiling

Database performance:
- EXPLAIN / EXPLAIN ANALYZE (SQL)
- Slow query log
- Index usage analysis
```

---

## Performance Bottleneck Analysis

### Bottleneck Identification Process

```
Step 1: Confirm bottleneck symptoms
- Slow response time? High error rate? Throughput plateau?

Step 2: Identify bottleneck layer
Application layer -> Database layer -> Network layer -> System layer

Step 3: Application layer investigation
- Algorithm complexity (O(n^2) -> O(n log n))
- Lock contention (synchronized/mutex locks)
- Thread pool configuration (too small causes queuing)
- Connection pool configuration (too small causes waiting)
- GC frequency and pause times
- Log I/O blocking

Step 4: Database layer investigation
- Slow queries (missing indexes/full table scans)
- Lock waits (row locks/table locks)
- Connection pool exhaustion
- Low cache hit rate
- Excessive data volume (sharding requirement)

Step 5: Network layer investigation
- Bandwidth bottleneck
- DNS resolution latency
- TCP connection establishment time
- SSL/TLS handshake time
- Proxy/CDN configuration

Step 6: System layer investigation
- CPU: top / htop / mpstat
- Memory: free / vmstat / sar
- Disk: iostat / iotop
- Network: netstat / ss / iftop
```

### Common Performance Anti-Patterns

```
1. N+1 Queries
   Problem: Executing database queries in a loop
   Solution: Use JOIN or batch queries

2. Premature Optimization
   Problem: Optimizing without performance data
   Solution: Measure first, then optimize

3. Unbounded Cache
   Problem: Cache grows indefinitely causing OOM
   Solution: Set cache eviction policies (LRU/TTL)

4. Synchronous Blocking
   Problem: High-latency operations blocking threads
   Solution: Asynchronous/non-blocking I/O

5. Oversized Response Bodies
   Problem: Returning unnecessary data
   Solution: Field filtering/pagination/lazy loading

6. Connection Leaks
   Problem: Not properly closing database/HTTP connections
   Solution: Use connection pools + try-with-resources

7. Serialization Overhead
   Problem: JSON serialization of large objects is slow
   Solution: Streamline data structures/use binary protocols

8. Cold Start Issues
   Problem: First request is slow
   Solution: Warm-up/lazy loading/connection pool pre-initialization
```

---

## Performance Optimization Recommendation Framework

### Optimization Priority

```
P0 - Immediate optimization (affects core functionality or user experience):
- APIs with response time > 3s
- Scenarios with error rate > 1%
- Memory leaks

P1 - Optimize as soon as possible (affects system stability):
- APIs with response time > 1s
- Resource utilization > 85%
- Database slow queries

P2 - Planned optimization (affects system scalability):
- APIs with response time > 500ms
- Cache hit rate < 80%
- Queries missing indexes

P3 - Continuous optimization (improves user experience):
- APIs with response time > 200ms
- Frontend resource loading optimization
- Database query optimization
```

### Optimization Recommendation Template

```markdown
### Performance Optimization Recommendation #[Number]

**Problem**: [Specific description]
**Current Metric**: [Current value]
**Target Metric**: [Target value]
**Impact Scope**: [Affected features/users]
**Optimization Approach**:
  - Option A: [Description] - Expected improvement: [X%]
  - Option B: [Description] - Expected improvement: [X%]
**Recommended Approach**: [A/B] and rationale
**Implementation Complexity**: Low/Medium/High
**Risk Assessment**: [Possible side effects]
**Verification Method**: [How to verify optimization effect]
```
