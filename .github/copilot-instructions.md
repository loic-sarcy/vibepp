# VibePP - AI Agent Instructions

> C++ desktop application for geology science, built with Qt 5 and CMake. AI agents should produce production-ready code.

## Project Structure

```
src/                    # Source code
.github/
  instructions/         # Detailed coding rules (MUST READ)
    cpp_rules.instructions.md      # C++ style, naming, mandatory rules
    coding_logic.instructions.md   # Language-agnostic design principles
    performances.instructions.md   # Performance optimization guidelines
    gitflow.instructions.md        # Git workflow (TBD)
  prompts/              # Reusable prompt templates
```

## Critical Rules for AI Agents

### Always Apply These Instructions
Before generating C++ code, internalize rules from `.github/instructions/`:
- **cpp_rules** → Naming, style, modern C++ patterns, Qt conventions
- **coding_logic** → Function design, readability, testability
- **performances** → Memory, cache efficiency, containers

### C++ Quick Reference

| Aspect | Required Pattern |
|--------|------------------|
| Brace style | Allman (braces on own line) |
| Naming | `m_member`, `_param`, `UpperCamelCase` classes |
| Null checks | `ptr == nullptr` (explicit, never `!ptr`) |
| Memory | `std::make_unique<T>()`, avoid raw `new`/`delete` |
| Loops | Range-based `for`, never Qt `foreach` |
| Enums | `enum class eColor { Red, SIZE };` |
| Comments | `//` only, Doxygen for docs |
| Headers | `#pragma once`, no `using namespace` |
| Qt connect | `&Sender::signal` syntax, never `SIGNAL()`/`SLOT()` macros |

### Code Generation Checklist
1. ✅ One class per file, filename matches class name
2. ✅ All members `private`/`protected` with getters/setters
3. ✅ `[[nodiscard]]` on functions returning values that shouldn't be ignored
4. ✅ `override` on all virtual function overrides
5. ✅ `const` correctness (methods, parameters, locals)
6. ✅ Early returns to reduce nesting
7. ✅ No magic numbers—use `constexpr` constants

## Build & Development

| Tool | Details |
|------|---------|
| **Language** | C++17 |
| **Build system** | CMake 3.16+ |
| **UI Framework** | Qt 5 |
| **Testing** | Google Test |

### Common Commands
```bash
# Configure
cmake -B build -DCMAKE_BUILD_TYPE=Debug

# Build
cmake --build build -j$(nproc)

# Run tests
ctest --test-dir build --output-on-failure
```

## Qt 5 Patterns

### Signal/Slot Connections
```cpp
// ✅ Correct - compile-time checked
connect(m_button, &QPushButton::clicked, this, &MyWidget::onButtonClicked);

// ❌ Wrong - runtime checked, error-prone
connect(m_button, SIGNAL(clicked()), this, SLOT(onButtonClicked()));
```

### QObject-derived Classes
```cpp
class GeologyDataModel : public QAbstractTableModel
{
    Q_OBJECT

public:
    explicit GeologyDataModel(QObject* _parent = nullptr);
    ~GeologyDataModel() override = default;

signals:
    void dataLoaded();

private:
    std::vector<SampleData> m_samples;
};
```

## Testing with Google Test

```cpp
#include <gtest/gtest.h>
#include "GeologyCalculator.h"

TEST(GeologyCalculatorTest, CalculatesPorosity)
{
    GeologyCalculator calc;
    constexpr double EXPECTED_POROSITY = 0.25;
    
    const double result = calc.calculatePorosity(100.0, 25.0);
    
    EXPECT_DOUBLE_EQ(result, EXPECTED_POROSITY);
}
```

## Domain: Geology Science

When generating geology-related code:
- Use SI units by default (meters, kilograms, pascals)
- Document unit expectations in function parameters
- Consider numerical precision for scientific calculations (`double` over `float`)
- Use descriptive domain terms: `porosity`, `permeability`, `stratigraphy`, `lithology`

## Integration Points

- **Atlassian MCP**: Configured in `.vscode/mcp.json` for Jira/Confluence integration

---
*For detailed rules with examples, see files in `.github/instructions/`*

