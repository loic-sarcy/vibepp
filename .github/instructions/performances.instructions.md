# Performance principles

> **Audience**: All developers and AI code agents.
> **Scope**: Language-agnostic performance principles and optimization practices
> **Note**: All examples are provided in C++ but this rules applies to any programming language.

---

Try as much as possible to follow these principles to write efficient code:

- Think before coding: Plan integration and modularity

```cpp
// ✅ Correct: Modular design with clear interfaces
class DataProcessor
{
public:
  [[nodiscard]] bool loadData(const std::string& _source);
  [[nodiscard]] bool processData();
  [[nodiscard]] bool saveData(const std::string& _destination);
private:
  std::vector<int> m_data;
};

// ❌ Incorrect: Monolithic function doing everything
void processDataFromSourceToDestination(const std::string& _source, const std::string& _destination)
{
  std::vector<int> data;
  // Load data from source
  // Process data from previous step
  // Save result data to destination
}
``` 

- Reduce complexity : Small, focused functions

```cpp
// ✅ Correct: Small, focused function
[[nodiscard]] int calculateSum(const std::vector<int>& _numbers) 
{
  int sum = 0;
  for (const int num : _numbers)
  {
    sum += num;
  }
  return sum;
}

// ❌ Incorrect: Large function doing multiple tasks
void processNumbers(const std::vector<int>& _numbers)
{
  int sum = 0;
  for (const int num : _numbers)
  {
    sum += num;
  }
  std::cout << "Sum: " << sum << std::endl;
  // Additional processing...
}
```

- Reduce branching : Minimize if-else chains

```cpp
enum ShapeType { CIRCLE, SQUARE };

class Shape 
{
public:
  [[nodiscard]] virtual ShapeType type() const = 0;
  [[nodiscard]] virtual double area() const = 0;
  [[nodiscard]] double radius() const { return m_radius; }
  [[nodiscard]] double side() const { return m_side; }

protected:
  double m_radius{1};
  double m_side{1};
};

class Circle : public Shape 
{
public:
  [[nodiscard]] ShapeType type() const override 
  {
    return CIRCLE;
  }
  [[nodiscard]] double area() const override 
  {
    return 3.14 * m_radius * m_radius; 
  }
};

class Square : public Shape 
{
public:
  [[nodiscard]] ShapeType type() const override 
  {
    return SQUARE;
  }
  [[nodiscard]] double area() const override 
  {
    return m_side * m_side; 
  }
};

// ✅ Correct: Using polymorphism to reduce branching
[[nodiscard]] double totalArea(const std::vector<Shape*>& _shapes) 
{
  double total = 0;
  for (const Shape* shape : _shapes)
  {
    total += shape->area();
  }
  return total;
}

// ❌ Incorrect: Using branching
[[nodiscard]] double totalArea(const std::vector<Shape*>& _shapes) 
{
  double total = 0;
  for (const Shape* shape : _shapes)
  {
    if (shape->type() == CIRCLE) 
    {
      total += 3.14 * shape->radius() * shape->radius();
    }
    else if (shape->type() == SQUARE) 
    {
      total += shape->side() * shape->side();
    }
  }
  return total;
}
```

- Optimize data structures : Choose the right ones for the task

```cpp
// ✅ Correct: Using unordered_set for fast lookups
#include <unordered_set>

[[nodiscard]] bool contains(const std::unordered_set<int>& _numbersSet, int _value) 
{
  // O(1) average time complexity for lookups
  return _numbersSet.find(_value) != _numbersSet.end();
}

// ❌ Incorrect: Using vector for lookups
#include <vector>

[[nodiscard]] bool contains(const std::vector<int>& _numbers, int _value) 
{
  // Linear search: O(n) time complexity
  for (int num : _numbers) 
  {        
    if (num == _value)        
      return true;
  }
  return false;
}
```

- Minimize memory allocations : Reuse memory when possible

```cpp
#include <vector>
class DataProcessor 
{
public:
  // ✅ Correct: Reusing preallocated buffer
  void processData(std::array<int, 4>& _input) 
  {
    std::swap(m_buffer, _input);
    // Further processing...
  }   

  // ❌ Incorrect: Allocating new memory each time
  void processDataInefficient(const std::array<int, 4>& _input)
  {
    std::array<int, 4> buffer = _input; // New allocation
    // Further processing...
  }
private:
  std::array<int, 4> m_buffer; // Reused buffer
};
```

- Use efficient algorithms : Prefer O(n * log(n)) over O(n^2)

```cpp
#include <vector>
#include <algorithm>
// ✅ Correct: Using std::sort (O(n log n))
void sortNumbers(std::vector<int>& _numbers)
{
  std::sort(_numbers.begin(), _numbers.end());
}

// ❌ Incorrect: Using bubble sort (O(n^2))
void bubbleSort(std::vector<int>& _numbers)
{
  const size_t n = _numbers.size();
  for (size_t i = 0; i < n; ++i)
  {
    for (size_t j = 0; j < (n - i - 1); ++j)
    {
      if (_numbers[j] > _numbers[j + 1])
      {
        std::swap(_numbers[j], _numbers[j + 1]);
      }
    }
  }
}
```

- Profile and benchmark : Identify bottlenecks before optimizing

✅ Correct: Use a profiler to identify slow functions (Use tools like gprof, Valgrind, or built-in profilers in IDEs)

❌ Incorrect: Guess which parts are slow without data (Avoid making assumptions without profiling)
 
- Parallelize tasks : Use multithreading for independent operations

```cpp
#include <vector>
#include <thread>
#include <numeric>  

// ✅ Correct: Parallel sum using multiple threads
[[nodiscard]] int parallelSum(const std::vector<int>& _numbers) 
{
  const size_t numThreads = std::thread::hardware_concurrency();
  std::vector<std::thread> threads;
  std::vector<int> partialSums(numThreads, 0);
  size_t blockSize = _numbers.size() / numThreads;

  for (size_t threadIndex = 0; threadIndex < numThreads; ++threadIndex) 
  {
    threads.emplace_back([&, threadIndex]() 
    {
      size_t start = threadIndex * blockSize;
      size_t end = (threadIndex == numThreads - 1) ? _numbers.size() : start + blockSize;
      partialSums[threadIndex] = std::accumulate(_numbers.begin() + start, _numbers.begin() + end, 0);
    });
  }

  for (std::thread& thread : threads) 
  {
    thread.join();
  }

  return std::accumulate(partialSums.begin(), partialSums.end(), 0);
}

// ❌ Incorrect (For large datasets): Single-threaded sum
[[nodiscard]] int singleThreadedSum(const std::vector<int>& _numbers) 
{
  return std::accumulate(_numbers.begin(), _numbers.end(), 0);
}
```

- Cache results : Store expensive computations

```cpp
#include <unordered_map>
// ✅ Correct: Caching results of expensive computations
class Fibonacci
{
public:
  [[nodiscard]] int compute(int n) 
  {
    if (n <= 1) 
      return n;   
    // Check if result is already cached
    if (m_cache.find(n) != m_cache.end())
      return m_cache[n];
    // Compute and cache the result
    int result = compute(n - 1) + compute(n - 2);
    m_cache[n] = result;
    return result;
  }
private:
  std::unordered_map<int, int> m_cache;
};

// ❌ Incorrect: No caching, leading to redundant computations
class FibonacciInefficient
{
public:
  [[nodiscard]] int compute(int n)
  {
    if (n <= 1) 
      return n;   
    return compute(n - 1) + compute(n - 2); // Exponential time complexity
  }
};
```

- Avoid premature optimization : Focus on clarity first

```cpp
// ✅ Correct: Clear and maintainable code
[[nodiscard]] int factorial(int n) 
{
  if (n <= 1) 
    return 1;   
  return n * factorial(n - 1);
}

// ❌ Premature optimization: Bit manipulation for simple task
int multiply(int a) {
    return a << 1; // Bit shift instead of a * 2
}
```

- Cache-friendly code : Sequential memory access patterns

```cpp
// Processes row-by-row (sequential memory access in row-major layout)
// CPU cache lines load contiguous memory, improving performance
#include <vector>

// ✅ Correct: Accessing elements in a cache-friendly manner
void processMatrixCacheFriendly(const std::vector<std::vector<int>>& matrix)
{
  const size_t rows = matrix.size();
  for (size_t i = 0; i < rows; ++i) 
  {
    const size_t cols = matrix[i].size();
    for (size_t j = 0; j < cols; ++j) 
    {
      // Process element matrix[i][j]
    }
  }
} 

// ❌ Incorrect: Accessing elements in a cache-unfriendly manner
void processMatrixCacheUnfriendly(const std::vector<std::vector<int>>& matrix) 
{
  const size_t rows = matrix.size();
  const size_t cols = matrix[0].size();
  for (size_t j = 0; j < cols; ++j)
  {
    for (size_t i = 0; i < rows; ++i) 
    {
      // Process element matrix[i][j]
    }
  }
}
```

- Know the standard libraries : Don't reinvent algorithm that are already present inside the STL (📚 Reference: [C++ Algorithm Library](https://en.cppreference.com/w/cpp/algorithm))

```cpp
#include <algorithm>
#include <vector>
// ✅ Correct: Using std::find from the standard library
[[nodiscard]] bool contains(const std::vector<int>& _numbers, int _value) 
{
  return std::find(_numbers.begin(), _numbers.end(), _value) != _numbers.end();
} 

// ❌ Wrong: Reinventing existing functionality
[[nodiscard]] bool containsCustom(const std::vector<int>& _numbers, int _value) 
{
  for (int num : _numbers) 
  {        
    if (num == _value)        
      return true;
  }
  return false;
}
```

---
*These principles apply across all programming languages and paradigms.*
