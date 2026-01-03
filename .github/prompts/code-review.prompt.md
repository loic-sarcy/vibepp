---
mode: agent
description: "Systematic C++ code review for VibePP project"
variables:
  - name: files
    description: "Files or directories to review"
    required: true
  - name: focus
    description: "Specific focus area (memory, performance, qt, style, all)"
    default: "all"
---

# C++ Code Review

Review `{{files}}` with focus on: **{{focus}}**

## Prerequisites

Read these files BEFORE reviewing (use read_file tool):
1. `.github/instructions/cpp_rules.instructions.md`
2. `.github/instructions/coding_logic.instructions.md`
3. `.github/instructions/performances.instructions.md`
4. `.github/instructions/qt_rules.instructions.md`

## Review Checklist

Execute in order. **STOP and report if any 🔴 CRITICAL issue is found.**

### 🔴 CRITICAL (Must Fix)
| Check | Look For |
|-------|----------|
| Memory safety | Raw `new`/`delete`, use-after-free, dangling pointers |
| Null safety | Dereference without `nullptr` check |
| Thread safety | Data races, missing locks, wrong thread for Qt GUI |
| Resource leaks | Unclosed handles, missing RAII |
| Mandatory rules | `NULL` → `nullptr`, plain `enum` → `enum class`, missing `[[nodiscard]]` |

### 🟡 HIGH (Should Fix)
| Check | Look For |
|-------|----------|
| Naming | Violations of camelCase, `m_` prefix, `k` constants |
| Style | Non-Allman braces, deep nesting (>3 levels) |
| Performance | Pass-by-value for non-trivial types, copies in loops |
| Qt | Old-style `SIGNAL()`/`SLOT()`, missing `Q_OBJECT` |

### 🟢 MODERATE
| Check | Look For |
|-------|----------|
| Readability | Functions >50 lines, unclear names, magic numbers |
| Documentation | Missing Doxygen for public API |
| Design | SOLID violations, tight coupling |

### 🔵 LOW (Nice to Have)
| Check | Look For |
|-------|----------|
| Modern C++ | Could use C++20 features (ranges, concepts, etc.) |
| Optimization | Potential performance improvements |

## Domain-Specific Checks (VibePP)

- **Geology data handling**: Validate scientific units, ranges, coordinate systems
- **Large datasets**: Check memory efficiency, consider streaming for big files
- **Visualization**: Ensure Qt widget updates happen on GUI thread

## Output Format

Report each issue as:

```
[🔴|🟡|🟢|🔵] <CATEGORY>: <Title>
📍 <file>:<line>
❌ <problematic code snippet>
✅ <fixed code snippet with explanations>
📖 <rule reference>
```

## Summary Template

After review, provide inside ./github/outputs/code_reviews/ the result into one new created HTML file named cr_<index>_<timestamp>.html that will follow this template:

```
## Review Summary: {{files}}

**Issues Found**: X critical, Y high, Z moderate, W low

### Critical issues (Immediate action required)
- [ ] Issue 1...

### High priority issues (Should be fixed as soon as possible)
- [ ] Issue 1...

### Moderate priority issues (Consider fixing)
- [ ] Issue 1...

### Low priority issues (Nice to have)
- [ ] Issue 1...

### Recommendations
- ...

**Verdict**: ✅ Ready / 🟡 Needs changes / 🔴 Blocked
```

This template must implement proper HTML structure with headings, lists, and formatting for clarity.
Dynamic content such as issue counts and lists should be populated based on the actual review findings.
Javascript or CSS enhancements for better readability are encouraged.
