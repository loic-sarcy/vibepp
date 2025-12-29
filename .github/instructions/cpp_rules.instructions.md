# C++ programming rules and code review guidelines

> **Audience**: Experienced C++ developers and AI code agents.
> **Scope**: C++ coding style, best practices, and mandatory rules.
> **Source**: 📚[Eliis Programming Rules](https://eliis.atlassian.net/wiki/spaces/DEV/pages/100434629/Programming+Rules)

---

## Quick Reference Summary

| Category | Rule | Do ✅ | Don't ❌ |
|----------|------|-------|---------|
| **Style** | Brace style | Allman (braces on own line) | K&R / attached braces |
| **Style** | Comments | `//` C++ style | `/* */` C style |
| **Naming** | Variables | `lowerCamelCase` | `snake_case` |
| **Naming** | Classes | `UpperCamelCase` | `lower_case` |
| **Naming** | Members | `m_value` | `value`, `_value` |
| **Naming** | Parameters | `_inputValue` | `inputValue` |
| **Naming** | Enums | `enum class eColor` | `enum Color` |
| **Naming** | Booleans | `isEnabled`, `hasData` | `enabled`, `data` |
| **Pointers** | Null check | `ptr == nullptr` | `!ptr`, `ptr == NULL` |
| **Pointers** | Null value | `nullptr` | `NULL`, `0` |
| **Memory** | Allocation | `std::make_unique<T>()` | `malloc`/`free` |
| **Memory** | Ownership | Smart pointers | Raw `new`/`delete` |
| **Types** | Booleans | `true`/`false` | `TRUE`/`FALSE` |
| **Types** | Constants | `constexpr`/`const` | `#define` |
| **Types** | Casts | `static_cast<T>()` | `(T)` C-style |
| **Types** | `auto` | When type is visible | When type is hidden |
| **Classes** | Members | `private`/`protected` | `public` data |
| **Classes** | Inheritance | Single / interfaces | Diamond inheritance |
| **Classes** | File structure | One class per file | Multiple classes |
| **Functions** | Override | `void f() override;` | `void f();` (implicit) |
| **Functions** | Return value | `[[nodiscard]]` | Ignorable results |
| **Functions** | Static utils | `namespace Utils {}` | `class Utils { static }` |
| **Loops** | Iteration | Range-based `for` | Qt `foreach` macro |
| **Conditionals** | Braces | Always use `{}` | Single-line without |
| **Conditionals** | Nesting | Early return | Deep nesting |
| **Switch** | Fallthrough | `[[fallthrough]]` | Implicit fallthrough |
| **Headers** | Guard | `#pragma once` | `#ifndef` guards |
| **Headers** | Namespace | Fully qualified | `using namespace` |
| **Qt** | Connect | `&Sender::signal` | `SIGNAL()`/`SLOT()` |
| **Threads** | Locking | `std::lock_guard` | Manual lock/unlock |
| **Threads** | Shared vars | `std::atomic<T>` | Unprotected access |

---

## 0. General

### 1. Allowed languages

English is the only allowed language for code, comments, commit messages, and documentation.

### 2. Documentation

All new code must be documented with Doxygen-style comments (📚 **Reference**: [Doxygen manual](https://www.doxygen.nl/manual/docblocks.html)). 
Comments must be meaningful. Obvious comments must be avoided: Use them only for explaining "why" or an unusual behavior. 

```cpp
// @brief Brief description of the function.
// @param[in] _param Description of input parameter.
// @return Description of returned value.
[[nodiscard]] int exampleFunction(const int _param);
```
---

## I. Coding style and naming conventions

### Brace style (Allman)

Braces on their own line, aligned with control statement.

```cpp
// ✅ Correct
while (condition)
{
    doSomething();
}

// ❌ Wrong
while (condition) {
  doSomething(); 
}
```

### Naming convention

| Element | Convention | Example |
|---------|-----------|---------|
| Variables | lowerCamelCase | `myVariable` |
| Methods/Functions | Start with a verb + lowerCamelCase | `computeValue()`, `getValue()` |
| Classes/Structs | UpperCamelCase | `MyClass`, `DataHolder` |
| Enums | Prefix `e` + PascalCase values | `enum class eState { Active, Inactive, SIZE };` |
| Member variables | Prefix `m_` + lowerCamelCase | `m_value`, `m_itemList` |
| Global constants | UPPER_SNAKE_CASE | `constexpr int IMG_SIZE = 0;` |
| Namespaces | lowerCamelCase | `namespace imageProcessing { }` |
| Macros | UPPER_SNAKE_CASE | `#define MAX_BUFFER_SIZE 1024` |
| Templates | Prefix `T` | `template<typename TData> class Container;` |
| Boolean variables | Prefix `is`/`has`/`can` | `isEnabled`, `hasData`, `canExecute` |
| Function parameters | Prefix `_` + lowerCamelCase | `void processData(int _inputValue);` |

📚 **Reference**: [Google C++ Style Guide](https://google.github.io/styleguide/cppguide.html#Naming)

---

## II. Mandatory rules

### 1. Boolean constants

Use lowercase `true`/`false`, never `TRUE`/`FALSE` (C legacy).

```cpp
// ✅ Correct
bool flag = true;

// ❌ Wrong
bool flag = TRUE;
```

### 2. `return` and `delete` operators

No parentheses—they are operators, not functions.

```cpp
// ✅ Correct
return value;
delete ptr;

// ❌ Wrong
return(value);
delete(ptr);
```

### 3. Null pointers

Use `nullptr`, never `NULL` or `0`.

```cpp
// ✅ Correct
Type* ptr = nullptr;
if (ptr == nullptr) 
{
  // ...
}

// ❌ Wrong
Type* ptr = NULL;
if (!ptr) 
{
  // ...
}
```

### 4. Explicit `nullptr` checks

Pointers are not booleans—always check explicitly.

```cpp
// ✅ Correct
if (ptr == nullptr) 
{
  // ...
}

// ❌ Wrong
if (!ptr) 
{
  // ...
}
```

### 5. Range-based loops

Use C++11 range-based `for`, never Qt `foreach` macro.

```cpp
// ✅ Correct
for (const auto& item : container) { }

// ❌ Wrong
foreach (const auto& item, container) { }
```

### 6. Braces for conditionals

Always use braces, even for single statements. Exception: single `return`, `continue`, or `break`.

```cpp
// ✅ Correct
if (condition)
{
  action();
}

// ❌ Wrong
if (condition) 
  action();
```

### 7. `override` keyword

Always use `override` when overriding virtual functions.

```cpp
// ✅ Correct
void process() override;

// ❌ Wrong
void process();
```

### 8. Enumation classes

Use `enum class`, not plain `enum` (📚 **Reference**: [C++ Core Guidelines Enum](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#Renum-class))

```cpp
// ✅ Correct
enum class eColor 
{
  Red,
  Green,
  Blue
};

// ❌ Wrong
enum eColor 
{
  Red,
  Green,
  Blue
};
```

### 9. Header guards

Use `#pragma once` inside header files, never in `.cpp` files.

### 10. Encapsulation

All class members must be `private` or `protected`. Provide public getters/setters as needed.

```cpp
// ✅ Correct
class Foo
{
public:
    [[nodiscard]] int getValue() const { return m_value; }
    void setValue(int _value) { m_value = _value; }
private:
    int m_value{0};
};

// ❌ Wrong: public member
class Foo
{
public:
    int m_value{0};
};
```

### 11. Inheritance

- **Never** use diamond inheritance
- **Avoid** multiple inheritance (Except for pure interfaces) (📚 **Reference**: [Diamond Problem](https://en.wikipedia.org/wiki/Multiple_inheritance#The_diamond_problem))

### 12. Namespace usage

Never use `using namespace` in headers. Use aliases in `.cpp` files if needed.

```cpp
// ✅ Correct
namespace ns = some::long::namespace;
ns::function();

// ❌ Wrong (in header)
using namespace std;
```

### 13. Constants

Use `constexpr`/`const` instead of `#define`. Group them in namespaces.

```cpp
// ✅ Correct
namespace settings
{
    constexpr int DEFAULT_WIDTH = 100;
}

// ❌ Wrong
#define DEFAULT_WIDTH 100
```

### 14. Memory allocation

Use `new`/`delete`, never `malloc`/`free`. Prefer smart pointers (📚 **Reference**: [Smart Pointers - cppreference](https://en.cppreference.com/w/cpp/memory))

```cpp
// ✅ Best
auto ptr = std::make_unique<Type>();

// ✅ Acceptable
Type* ptr = new Type();
delete ptr;

// ❌ Wrong
Type* ptr = (Type*)malloc(sizeof(Type));
free(ptr);
```

### 15. Comments

Use C++ style `//`, never C-style `/* */` for multi-line.

```cpp
// ✅ Correct
// This is a comment      
// that spans multiple lines.

// ❌ Wrong 
/* This is a comment
   that spans multiple lines. */
```

### 16. `const` correctness

- Mark non-modifying methods `const`
- Use `const` references for input parameters
- Use `const` for local variables that don't change

```cpp
// ✅ Correct
void process(const std::string& input) const;

// ❌ Wrong
void process(std::string input);
```

### 17. Never use `const_cast`

Design issue indicator. Use `mutable` for caching if needed.

```cpp
// ✅ Correct
class Cache
{
public:   
    [[nodiscard]] int getValue() const 
    {
        if (!m_cached)
        {
            m_value = computeValue();
            m_cached = true;
        }
        return m_value;
    }
private:
    mutable int m_value{0};
    mutable bool m_cached{false};
};

// ❌ Wrong
void modifyConst(const Type* ptr)
{
    if (ptr == nullptr)
      return;
    Type* modifiable = const_cast<Type*>(ptr);
    modifiable->changeState();
}
``` 

### 18. Rule of zero/three/five

Aim for **zero**. If you define destructor, copy constructor, or copy assignment—define all three (or five with move semantics) (📚 **Reference**: [Rule of Three/Five/Zero](https://en.cppreference.com/w/cpp/language/rule_of_three))

```cpp
// Rule of five with inheritance
class Base
{
public:
    Base(const Base&) = default;
    Base(Base&&) = default;
    Base& operator=(const Base&) = default;
    Base& operator=(Base&&) = default;
    virtual ~Base() = default;
};
```

### 20. `[[fallthrough]]` attribute

Use in switch statements for intentional fallthrough.

```cpp
switch (value)
{
    case A:
    {
        init();
        [[fallthrough]];
    }
    case B:
    {
        process();
        break;
    }
    default:
    {
        handleDefault();
        break;
    }
}
```

### 21. `[[nodiscard]]` attribute

Use for functions whose return value must not be ignored (ownership transfer, error codes).

```cpp
// ✅ Correct
[[nodiscard]] std::unique_ptr<Result> createResult();

// ❌ Wrong 
int getValue(); // return value can be ignored :-(
```

### 22. Variable initialization

- Always initialize variables before use
- Initialize as close to usage as possible
- Use C++17 init-statement in `if` when appropriate

```cpp
// ✅ Best: reduce scope
if (auto* result = compute(); result != nullptr)
{
    use(result);
}

// ✅ Good
int value = compute();
if (value > threshold) { }

// ❌ Wrong
int value;
// ... many lines ...
value = compute();
```

### 23. One class per file

File name must match class name. Keep filenames unique across project.

### 24. `auto` keyword

Only use `auto` when type is visible on same line.

```cpp
// ✅ Correct
auto ptr = std::make_unique<MyType>();
// ❌ Wrong: type not visible
auto it = container.begin();
// ❌ Wrong: type not visible
auto result = computeSomething();
```

### 25. Static functions vs namespace

Prefer namespace functions over classes with only static methods.

```cpp
// ✅ Correct
namespace Utils
{
    void helper();
}

// ❌ Wrong
class Utils
{
public:
    static void helper();
};
```

### 26. Array notation

Use `[]` syntax to distinguish arrays from pointers.

```cpp
// ✅ Clear semantics
void process(double data[], int size);
const int values[] = {1, 2, 3};

// ❌ Ambiguous
void process(double* data, int size);
const int* values = new int[3]{1, 2, 3};
```

### 27. Optional parameters

Prefer overloads over pointer with `nullptr` default.

```cpp
// ✅ Correct
void process();
void process(const Config& config);

// ❌ Wrong
void process(Config* config = nullptr);
```

---

### 28. Magic numbers

Avoid magic numbers; use named constants instead.

```cpp
// ✅ Correct
constexpr int MAX_RETRIES = 42;
for (int i = 0; i < MAX_RETRIES; ++i) 
{
  // ...
}  

// ❌ Wrong
for (int i = 0; i < 42; ++i) 
{
  // ...
}
```   

### 29. Exception safety

Ensure code is exception-safe, using RAII and strong exception guarantees where possible.

```cpp
// ✅ Correct
std::vector<int> createVector()
{
    std::vector<int> vec;
    // Operations that may throw
    return vec; // Strong guarantee
}
// ❌ Wrong
void process()
{
    Resource* res = new Resource();
    // Operations that may throw
    delete res; // May leak if exception occurs
}
```

### 30. Avoid C-style casts

Use C++ casts (`static_cast`, `dynamic_cast`, `const_cast`, `reinterpret_cast`) for clarity and safety.

```cpp
// ✅ Correct
auto basePtr = static_cast<Base*>(derivedPtr); 

// ❌ Wrong
auto basePtr = (Base*)derivedPtr;
```

### 31. Destructor

If a class intended to be used as base class, its destructor must be declared `virtual`.

```cpp
// ✅ Correct
class Base
{
public:
    virtual ~Base() = default;
    virtual void doSomething() = 0;
};      

// ❌ Wrong
class Base
{
public:
    ~Base() = default; // Non-virtual destructor
    virtual void doSomething() = 0;
};
```

### 32. Temporary items in range-based for loops

Avoid creating temporary items in range-based for loops when iterating over Qt containers. Use references to avoid unnecessary copies.

```cpp
std::vector<std::string> stringList {"one", "two", "three"};
// ✅ Correct
for (const std::string& str : stringList) // Use reference to avoid copy
{
    // Do something with str
}
   
// ❌ Wrong
for (std::string str : stringList) // Creates a copy of each item
{
    // Do something with str
}
```

### 33. Temporary iterators in for loops

When iterating over containers, avoid creating temporary iterators in for loops.

```cpp
// ✅ Correct
std::vector<Item> itemList = getItemList();
for (auto it = itemList.begin(); it != itemList.end(); ++it) // Use iterator
{
    processItem(*it);
}

// ❌ Wrong
for (auto it = getItemList().begin(); it != getItemList().end(); ++it) // Creates temporary container
{
    processItem(*it);
}
```

### 34. Explicit constructors

Mark single-argument constructors as `explicit` to prevent unintended implicit conversions.

```cpp
// ✅ Correct
class MyClass
{
public:
    explicit MyClass(int _value) : m_value(_value) 
    {
    }
private:
    int m_value;
};

// ❌ Wrong
class MyClass
{
public:
    MyClass(int value) : m_value(value) 
    {
    }
private:
    int m_value;
};
```

### 35. Reserve capacity for containers

When the size of a container is known in advance, use `reserve()` to allocate memory upfront and avoid multiple reallocations.

```cpp
constexpr int NUM_ELEMENTS = 100;
// ✅ Correct
std::vector<int> numbers;
numbers.reserve(NUM_ELEMENTS); // Reserve space for 100 elements
for (int i = 0; i < NUM_ELEMENTS; ++i)
{
    numbers.push_back(i);
}

// ❌ Wrong
std::vector<int> numbers;
for (int i = 0; i < NUM_ELEMENTS; ++i)
{
    numbers.push_back(i); // May cause multiple reallocations
}
```

---

## III. Guidelines (Recommended)

### 1. Performance

| Practice | Rationale |
|----------|-----------|
| Use `std::vector` over `std::list` | Contiguous memory, better cache |
| Use `reserve()` | Avoid reallocation |
| Use `emplace_back()` over `push_back()` | Avoid copy construction |
| Prefer `unique_ptr` over `shared_ptr` | Lower overhead |
| Use references over pointers | No null checks needed |
| Use forward declarations in headers | Reduce compile time |
| Order class members by size | Reduce padding |

### 2. Readability

| Practice | Example |
|----------|---------|
| Use initializer lists | `Foo(int x) : m_x(x) {}` |
| Use delegating constructors | `Foo() : Foo(0) {}` |
| Reduce indentation via early return | Exit early on precondition failures |
| Use local variables for debugging | `auto val = compute(); use(val);` |
| Comment unused parameters | `void func(int /*unused*/)` |

### 3. Container best practices

```cpp
// ⚠️ operator[] inserts default if key missing
std::unordered_map<K, V> map;
map[key]; // Creates entry if not exists!

// ✅ Use find() or contains()
if (auto it = map.find(key); it != map.end()) { }
```

### 4. Conditional statements

Reduce nesting by using early returns.

```cpp
// ✅ Correct: Reduce nesting with early return
if (!isValid())
    return;
process(); 

// ❌ Incorrect: Deep nesting
if (isValid())
{
    process();
}
```

---

## IV. Files organization

### 1. File naming

Files should be lowercase named and should not contain spaces nor underscores.
Files should match the classname.

- Header files: `classname.h`
- Source files: `classname.cpp`

### 2. Header file structure
```cpp
<classname.h>
------------
#pragma once

#include <QObject>  // Sorted alphabetically

class ClassName : public QObject
{
Q_OBJECT

public:
    // Constructors
    ClassName();
    explicit ClassName(int _value);
    ~ClassName() override;

    // Operators
    ClassName& operator=(const ClassName& _other);

    // Getters
    int getValue() const;

    // Setters
    void setValue(int _value);

    // Methods
    void process() const;

signals:
    void completed();

public slots:
    void onTriggered();

protected:
    virtual void doWork();

private:
    QString m_name;
    int m_value{0};
};
```

### Source file structure

```cpp
<classname.cpp>
---------------
// Eliis
#include "ClassName.h"  // #1) Own header
// Qt
#include <QDebug>      // #2) Other includes


ClassName::ClassName() // #3) Constructors
{
}

ClassName::~ClassName() // #4) Destructor
{
}

// #5) Other methods
ClassName& ClassName::operator=(const ClassName& _other)
{
    if (this != &_other)
    {
        m_name = _other.m_name;
        m_value = _other.m_value;
    }
    return *this;
}

int ClassName::getValue() const
{
    return m_value;
}

void ClassName::setValue(int _value)
{
    m_value = _value;
}

void ClassName::process() const
{
}

void ClassName::onTriggered()
{
}

void ClassName::doWork()
{
}

```

---

## V. Concurrency guidelines

When writing multithreaded code, follow these guidelines to ensure thread safety and avoid common pitfalls:

### 1. std::thread usage

Use `std::thread`, `std::mutex` and `std::lock_guard` from the C++11 standard library for threading and synchronization.

```cpp
#include <thread>
#include <mutex>    

std::mutex mtx;

void threadFunction()
{
    std::lock_guard<std::mutex> lock(mtx);
    // Thread-safe operations
}

std::thread t1(threadFunction);
std::thread t2(threadFunction);
t1.join();
t2.join();
```

### 2. Task-based parallelism

Prefer task-based parallelism using `std::async` or thread pools over manual thread management.

```cpp
#include <future>
auto futureResult = std::async(std::launch::async, []() {
    // Perform computation
    return computeValue();
});
int result = futureResult.get();
``` 

### 4. Avoid data races

Ensure that shared data is accessed in a thread-safe manner to prevent data races and undefined behavior.

```cpp
#include <atomic>

std::atomic<int> counter{0};

void incrementCounter()
{
    counter.fetch_add(1, std::memory_order_relaxed);
}
``` 

### 5. Atomic operations

Use `std::atomic` for simple shared variables to avoid data races.

```cpp
#include <atomic>

std::atomic<bool> flag{false};

void setFlag()
{
    flag.store(true, std::memory_order_release);
}

bool checkFlag()
{
    return flag.load(std::memory_order_acquire);
}
```

### 6. Use thread-safe data structures

When sharing data between threads, use thread-safe data structures or protect access with mutexes.

```cpp
#include <vector> // std::vector is not thread-safe
#include <mutex>

std::vector<int> sharedData;
std::mutex dataMutex;

void addData(int value)
{
    std::lock_guard<std::mutex> lock(dataMutex);
    sharedData.push_back(value);
}
```

---

*Based on 📚[C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines) and 📚[Google C++ Style Guide](https://google.github.io/styleguide/cppguide.html)*

---