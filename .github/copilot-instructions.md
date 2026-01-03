applyTo: "**/*"
description: "Configuration pour le projet VibePP"
---

# VibePP - AI Agent Instructions

> C++ desktop application for geology science, built with Qt 5 and CMake. AI agents should produce production-ready code.

## Project Structure

```
src/                    # Source code
.github/
  instructions/         # Detailed coding rules (MUST BE READ EACH TIME BEFORE GENERATING CODE)
    cpp_rules.instructions.md      # C++ style, naming, mandatory rules
    coding_logic.instructions.md   # Language-agnostic design principles
    performances.instructions.md   # Performance optimization guidelines
    qt_rules.instructions.md       # Qt-specific best practices
  outputs/
    code_reviews/       # Generated code review reports
  prompts/              # Reusable prompt templates
  copilot-instructions.md  # This file
```

## Build & Development

| Tool | Details |
|------|---------|
| **Language** | C++20 |
| **Build system** | CMake 3.16+ |
| **UI Framework** | Qt 5 |

---
*For detailed rules with examples, see files in `.github/instructions/`*
