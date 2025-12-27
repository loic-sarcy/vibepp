# Coding logic principles

> **Audience**: All developers and AI code agents.
> **Scope**: Language-agnostic principles and best practices for writing clean, maintainable, and efficient code.
> **Note**: All examples are provided in C++ but this rules applies to any programming language.

---

Try as much as possible to follow these belowed principles when designing, reviewer or implementing code.

## 1. General principles

### 1.0. Testability

Code should be designed to be easily testable. This includes writing modular code with clear interfaces, minimizing dependencies, and using dependency injection where appropriate.

### 1.1. Single-purpose functions

Functions should perform a single, well-defined task.
If a function does more than one thing, consider splitting it into multiple functions. 
Functions should ideally fit within a single screen without scrolling. If a function is too long, it have to be broken down into smaller ones.

```cpp
// ✅ Correct
void loadData();
void processData();

// ❌ Wrong
void loadAndProcessData();
```

### 1.2. Meaningful naming

Choose clear, meaningful and descriptive names for variables, functions, classes, and modules that convey their purpose.
Name should reflect the intent and functionality of the entity.

```cpp
// ✅ Correct
int calculateTotalPrice(const std::vector<Item>& items);
// ❌ Wrong
int calc(const std::vector<Item>& itms);
```

### 1.3. Nested else/if statements

Encapsulate nested conditions into separate functions.

```cpp
// ✅ Correct: Encapsulate nested conditions
[[nodiscard]] bool isEligible(const int _age, const bool _hasPermission)
{
    return _age >= 18 && _hasPermission;
}

void process(const int _age, const bool _hasPermission)
{
    if (isEligible(_age, _hasPermission))
    {
        // Process
    }
}

// ❌ Incorrect: Nested conditions
void process(const int _age, const bool _hasPermission)
{
    if (_age >= 18)
    {
        if (_hasPermission)
        {
            // Process
        }
    }
}
```

### 1.4. Readibility

Code should be easy to read, understand and maintain. Use consistent indentation, spacing, and formatting.

```cpp
// ✅ Correct
for (int i = 0; i < 10; ++i)
{
    std::cout << i << std::endl;
}
// ❌ Wrong
for(int i=0;i<10;++i){std::cout<<i<<std::endl;}
```

### 1.5. Inputs

A value check of input parameters should be performed at the begining of a method in order to ensure the integrity and security of the application.

```cpp
// ✅ Correct
void setAge(int _age)
{
  if (_age < 0 || _age > 150)
  {
    std::cerr << "Age must be between 0 and 150." << std::endl;
    return;
  }
  m_age = _age;
}

// ❌ Incorrect
void setAge(int _age)
{
    m_age = _age;
}
```

## 2. Design principles

### 2.1. **RAII** (Resource acquisition is initialization):
Encapsulate resources in objects. Constructor acquires, destructor releases ( 📚 **Reference**: [RAII - Wikipedia](https://en.wikipedia.org/wiki/Resource_acquisition_is_initialization) )

```cpp
// ✅ Correct RAII example

class FileHandle
{
public:
    FileHandle(const std::string& path) : m_file(fopen(path.c_str(), "r"))
    {
        if (m_file == nullptr)
        {
          throw std::runtime_error("Failed to open");
        }
    }
    ~FileHandle()
    {
       if (m_file != nullptr)
       {
         fclose(m_file);
         m_file = nullptr;
       }
    }
private:
    FILE* m_file{nullptr};
};

// ❌ Incorrect: Manual resource management
void readFile(const std::string& path)
{
    FILE* file = fopen(path.c_str(), "r");
    if (file == nullptr)
    {
        throw std::runtime_error("Failed to open");
    }
    fclose(file); // Risk of forgetting to close or exceptions causing leaks
}
```

### 2.2. **DRY** (Don't repeat yourself)

Reuse code, avoid duplication. This enhances maintainability because changes need to be made in only one place.

```cpp
// ✅ Correct
[[nodiscard]] constexpr bool isEven(int number) 
{
    return number % 2 == 0;
}
constexpr bool isEven4 = isEven(4);
constexpr bool isEven7 = isEven(7);

// ❌ Incorrect: Duplicated logic
constexpr bool isEven4 = (4 % 2 == 0);
constexpr bool isEven7 = (7 % 2 == 0);
```

### 2.3. **KISS** (Keep it simple, stupid): 

Simple solutions over complex ones

```cpp
// ✅ Correct: Simple and clear
[[nodiscard]] int add(int a, int b)
{
  return a + b;
}

// ❌ Bad: Overly complex
[[nodiscard]] int add(int a, int b)
{
  int sum = 0;
  for (int i = 0; i < b; ++i)
  {
    sum += 1;
  }
  for (int i = 0; i < a; ++i)
  {
    sum += 1;
  }
  return sum;
}
```

### 2.4. **YAGNI** (You Aren't Gonna Need It):

Avoid premature optimization/features

```cpp
// ✅ Correct: Implement features as needed
class Feature
{
public:
  void perform()
  {
    // Implementation here
  }
};

// ❌ Incorrect: Avoid this unused complex features
class Feature 
{
public:
  void perform()
  {
    // Complex implementation for future needs
  }
  void futureFeature()
  {
    // Unused complex feature
  }
};
```
### 2.5. **Composition over inheritance**:

Prefer composition to achieve code reuse

```cpp
// ✅ Correct: Using composition
class Engine
{
public:
  void start()
  {
    // Start engine
  }
};    

class Car
{   
public:
  Car() : engine() 
  {
  }
  void start() 
  {
    engine.start();
  }
private:
  Engine engine;
};

// ❌ Incorrect: Using inheritance unnecessarily
class Vehicle
{
public:
  void start() 
  { 
    // Start vehicle 
  }
};
class Car : public Vehicle
{
  // Inherits start() but may not need all Vehicle features
};
```

### 2.6. **SOLID** principles:

#### 2.6.1 Single responsibility principle

```cpp
// ✅ Correct: Each class has a single responsibility
class User 
{
public:
  void setName(const std::string& name) 
  {
    m_name = name;
  }
  [[nodiscard]] const std::string& getName() const 
  {
    return m_name;
  }
private:
  std::string m_name;
};

class UserRepository
{      
public:
  void save(const User& user) const
  {
    // Code to save user to database
  }
};

// ❌ Incorrect: Multiple responsibilities in one class
class User 
{
public:
  void setName(const std::string& name)
  { 
    m_name = name;
  }
  [[nodiscard]] const std::string& getName() const 
  {
    return m_name;
  }
  void save() const
  {
    // Code to save user to database
  }
private:
  std::string m_name;
};
  ```

#### 2.6.2 Open/closed principle

```cpp
// ✅ Correct: Open for extension, closed for modification
class Shape 
{
public:
    [[nodiscard]] virtual double area() const = 0;
};  

class Circle : public Shape {
public:
    Circle(const double _r) : m_radius(_r) 
    {
    }
    [[nodiscard]] double area() const override 
    {
      return 3.14 * m_radius * m_radius; 
    }
private:
    double m_radius;
};

class Rectangle : public Shape {
public: 
    Rectangle(const double _w, const double _h) : m_width(_w), m_height(_h) 
    {
    }
    [[nodiscard]] double area() const override 
    {
      return m_width * m_height; 
    }
private:
    double m_width,
    double m_height;
};

// ❌ Incorrect: Modifying existing code for new shapes
class Shape {     
public:
  enum class Type 
  {
    CIRCLE,
    RECTANGLE
  };
  
  Shape(const Type _t) : m_type(_t) 
  {
  }
  [[nodiscard]] double area() const 
  {
    if (m_type == Type::CIRCLE) {
      // Circle area calculation
    } else if (m_type == Type::RECTANGLE) {
      // Rectangle area calculation
    }
    return 0;
  }
private:
  Type m_type;
};
```

#### 2.6.3 Liskov substitution principle

```cpp
// ✅ Correct: Subtypes can replace their base types
class Bird 
{
public:
  [[nodiscard]] virtual bool canFly() const = 0;
};    

class Sparrow : public Bird
{
public:
  [[nodiscard]] bool canFly() const override
  {
    return true;
  }
};

class Penguin : public Bird
{
public:
  [[nodiscard]] bool canFly() const override
  {
    return false;
  }
};

// ❌ Incorrect: Subtype violates base type expectations
class Bird 
{
public:
  [[nodiscard]] virtual void fly() const = 0;
};    
class Sparrow : public Bird
{
public:
  void fly() const override
  {
    // Flying implementation
  }
};
class Penguin : public Bird
{
public:
  void fly() const override
  {
    throw std::logic_error("Penguins can't fly");
  }
};
``` 

#### 2.6.4 Interface segregation principle

```cpp
// ✅ Correct: Specific interfaces
class Printer
{
public:   
  virtual void printDocument(const std::string& _doc) = 0;
};  

class Scanner
{
public:   
  virtual void scanDocument(const std::string& _doc) = 0;
};  

class MultiFunctionDevice : public Printer, public Scanner
{
public:
  void printDocument(const std::string& _doc) override
  {
    // Print implementation
  }
  void scanDocument(const std::string& _doc) override
  {
    // Scan implementation
  }
};

// ❌ Incorrect: Fat interface  
class MultiFunctionDevice
{
public:   
  virtual void printDocument(const std::string& _doc) = 0;
  virtual void scanDocument(const std::string& _doc) = 0;
  virtual void faxDocument(const std::string& _doc) = 0;
};
```

#### 2.6.5 Dependency Inversion Principle

```cpp
// ✅ Correct: Depend on abstractions
class Database
{
public:
  virtual void connect() = 0;
};

class MySQLDatabase : public Database
{
public:
  void connect() override
  {
    // MySQL connection implementation  
  }
};

class Application
{
public:
  Application(Database& db) : m_database(db)
  {
  }
  void start()
  {
    m_database.connect();
  }
private:
  Database& m_database;
};

// ❌ Incorrect: Depend on concrete implementations
class MySQLDatabase
{
public:
  void connect()
  {
    // MySQL connection implementation
  }
};

class Application
{
public:
  Application() : m_database()
  {
  }
  void start()
  {
    m_database.connect();
  }
private:
  MySQLDatabase m_database;
};
```

## 3. Performance principles

Try as much as possible to follow these principles to write efficient code:

- **Think before coding**: Plan integration and modularity
- **Reduce complexity**: Small, focused functions
- **Reduce branching**: Straightforward algorithms for optimization
- **Cache-friendly code**: Sequential memory access patterns
- **Know the standard libraries**: Don't reinvent algorithms (📚 **Reference**: [C++ Algorithm Library](https://en.cppreference.com/w/cpp/algorithm))

---

*These principles apply across all programming languages and paradigms.*
