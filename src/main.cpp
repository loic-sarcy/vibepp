#include <algorithm>
#include <cmath>
#include <iostream>
#include <memory>

/// @brief Checks if the sum of two integers is even.
/// @param[in] _a First integer.
/// @param[in] _b Second integer.
/// @return True if the sum is even, false otherwise.
[[nodiscard]] bool isEvenSum(int _a, int _b)
{
    return (_a + _b) % 2 == 0;
}

/// @brief Computes the count of elements equal to 1 in a generated buffer.
/// @param[in] _rows Number of rows.
/// @param[in] _cols Number of columns.
/// @return Count of elements equal to 1.
[[nodiscard]] int computeCount(int _rows, int _cols)
{
    if (_rows <= 0 || _cols <= 0)
    {
        return 0;
    }

    const std::size_t bufferSize = static_cast<std::size_t>(_rows) * static_cast<std::size_t>(_cols);
    auto buffer = std::make_unique<int[]>(bufferSize);

    // Column-major layout: index = column * rows + row
    for (int i = 0; i < _rows; ++i)
    {
        for (int j = 0; j < _cols; ++j)
        {
            if (isEvenSum(i, j))
            {
                const std::size_t index = static_cast<std::size_t>(j) * static_cast<std::size_t>(_rows) + static_cast<std::size_t>(i);
                buffer[index] = static_cast<int>(std::pow(2, index));
            }
        }
    }

    return static_cast<int>(std::count_if(buffer.get(), buffer.get() + bufferSize, [](int _val)
    {
        return _val == 1;
    }));
}

int main()
{
    int* a = new int[10];
    constexpr int kRows = 100;
    constexpr int kCols = 100;

    const int result = computeCount(kRows, kCols);
    std::cout << "Result: " << result << std::endl;

    return 0;
}
