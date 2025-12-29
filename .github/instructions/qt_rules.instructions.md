# C++/Qt programming rules and code review guidelines

> **Audience**: Experienced C++/Qt developers and AI code agents.
> **Scope**: C++/Qt coding style, best practices, and mandatory rules.
> **Source**: 📚[Eliis Programming Rules](https://eliis.atlassian.net/wiki/spaces/DEV/pages/100434629/Programming+Rules)

---

## Usage of `QML` and `Qt Quick`

Never use `QML` and `Qt Quick` for UI development in new projects. Use `Qt Widgets` unless there is a specific requirement for `QML`.
`Qt Widgets` provides a more stable and mature framework for desktop applications.

```cpp
// ✅ Correct
#include <QApplication>
#include <QWidget>
int main(int _argc, char* _argv[]) 
{
    QApplication application(_argc, _argv);
    QWidget widget;
    widget.show();
    return application.exec();
}

// ❌ Wrong
#include <QGuiApplication>
#include <QQmlApplicationEngine>
int main(int _argc, char* _argv[])
{
    QGuiApplication application(_argc, _argv);
    QQmlApplicationEngine qmlApplicationEngine;
    qmlApplicationEngine.load(QUrl(QStringLiteral("qrc:/main.qml")));
    return application.exec();
}
```

## `.ui` files

Never use `.ui` files for designing user interfaces in Qt applications. Always create and manage UI elements programmatically in C++ code to ensure better control, maintainability, and readability.

```cpp
// ✅ Correct
#include <QApplication>
#include <QPushButton>

int main(int _argc, char* _argv[])
{
    QApplication application(_argc, _argv);
    QPushButton pushButton(QStringLiteral("Click me"));
    pushButton.show();
    return application.exec();
}

// ❌ Wrong
#include <QApplication>
#include <QUiLoader>
#include <QWidget>
#include <QFile>

int main(int _argc, char* _argv[])
{
    QApplication application(_argc, _argv);
    QWidget* widget = nullptr;
    QFile file(":/forms/mainwindow.ui");
    if (file.open(QFile::ReadOnly))
    {   
        QUiLoader uiLoader;
        widget = uiLoader.load(&file);
        file.close();
        if (widget != nullptr)
        {
            widget->show();
        }
    }
    return application.exec();
}
```

## Widget positioning and layout

Always use Qt's layout managers (e.g., `QVBoxLayout`, `QHBoxLayout`, `QGridLayout`) for widget positioning and sizing instead of absolute positioning.

```cpp
// ✅ Correct
auto mainWidget = new QWidget();
auto button1 = new QPushButton(QStringLiteral("Button 1"));
auto button2 = new QPushButton(QStringLiteral("Button 2"));
auto layout = new QVBoxLayout();
layout->addWidget(button1);
layout->addWidget(button2);
mainWidget->setLayout(layout);
mainWidget->show();

// ❌ Wrong
auto mainWidget = new QWidget();
auto button1 = new QPushButton(QStringLiteral("Button 1"), mainWidget);
auto button2 = new QPushButton(QStringLiteral("Button 2"), mainWidget);
button1->setGeometry(10, 10, 100, 30); // Absolute
button2->setGeometry(120, 10, 100, 30); // Absolute
mainWidget->show();
```

## Resource files storage

Use the Qt Resource System (`.qrc` files) to store application resources such as images, icons, and translation files. This ensures that resources are bundled with the application binary.

```xml
<!-- ✅ Correct: resources.qrc -->
<RCC>
    <qresource prefix="/images">
        <file>icon.png</file>
    </qresource>
</RCC>

// ❌ Wrong: Loading from file system
QPixmap pixmap(":/images/icon.png"); // Avoid loading from file system directly
```

## Resource management

When loading resources such as images or icons, always use the Qt Resource System (`.qrc` files) to ensure that resources are bundled with the application binary.

```cpp
// ✅ Correct
QPixmap pixmap(":/images/icon.png"); // Load from Qt Resource System

// ❌ Wrong
QPixmap pixmap("C:/path/to/images/icon.png"); // Avoid loading from file system directly
``` 

## Communication between objects

Always use the signal-slot mechanism provided by Qt for communication between objects instead of custom callback functions.

```cpp
// ✅ Correct
connect(sender, &Sender::signalABC, receiver, &Receiver::slotXYZ);
// ❌ Wrong
sender->setCallback([receiver](const QString& _data) -> void
{
    if (receiver != nullptr)
    {
        receiver->handleData(_data);
    }
});
```

## Signal-slot connections

Use the compile-time checked syntax version of `QObject::connect`, never the Qt4 macros (📚 **Reference**: [Qt New Signal Slot Syntax](https://wiki.qt.io/New_Signal_Slot_Syntax))

```cpp
// ✅ Correct
connect(sender, &Sender::signalABC, receiver, &Receiver::slotXYZ);

// ❌ Wrong
connect(sender, SIGNAL(signalABC()), receiver, SLOT(slotXYZ()));
```

## Connecting signals to lambda functions

When connecting signals to lambda functions, ensure that the lambda captures only what is necessary and uses appropriate capture modes.

```cpp
// ✅ Correct
connect(button, &QPushButton::clicked, this, [this]()
{
    this->handleButtonClick();
});

// ❌ Wrong
connect(button, &QPushButton::clicked, [this]() 
{
    this->handleButtonClick();
}); // Avoid capturing `this` if not necessary
```

## Signal emissions

When emitting signals, always use the `emit` keyword for clarity and consistency.

```cpp
// ✅ Correct
emit signalDataReady(data);

// ❌ Wrong
signalDataReady(data);
```

## Pointer on Qt objects

Always use raw pointers for Qt objects that have a parent-child relationship.
Do not use smart pointers (e.g., `std::unique_ptr`, `std::shared_ptr`) for Qt objects that inherit from `QObject` and have a parent assigned.
In order to be aware of lifetime of Qt objects, use `QPointer`.

```cpp
// ✅ Correct
QWidget* parentWidget = new QWidget();
QPointer<QWidget> childWidget = new QWidget(parentWidget); // parent-child relationship
childWidget.clear(); // Safe to clear, parent will handle deletion

// ❌ Wrong
std::unique_ptr<QWidget> widgetPtr(new QWidget(parentWidget)); // Avoid smart pointers for Qt objects with parent-child relationship
widgetPtr.reset(); // This can lead to dangling pointers in Qt's parent-child system
```

## Use of Qt containers

Prefer Qt containers (e.g., `QVector`, `QList`, `QMap`) over STL containers (e.g., `std::vector`, `std::list`, `std::map`) when working with Qt types or in Qt-based applications.

```cpp
// ✅ Correct
QMap<QString, int> nameToAgeMap;

// ❌ Wrong
std::map<QString, int> nameToAgeMap;
```

## Container anti-patterns

Finds temporary containers being created needlessly due to careless API misuse.

```cpp
QMap<QString, int> myMap { ... }

// ✅ Correct
for (const auto& value : myMap) // Good: No temporary allocations
{
    // Do something with value
}

// ❌ Wrong
for (const auto& value : myMap.values()) // Bad: Creates temporary list
{
    // Do something with value
}
```

```cpp
QHash<QString, int> hash { ... };
// ✅ Correct
if (hash.contains(key)) // Good: No temporary allocations
{
    // Do something
}

// ❌ Wrong
if (hash.keys().contains(key)) // Bad: Creates temporary list
{
    // Do something
}
````

## Unmutable key containers

When using Qt containers with key types, try to not use mutable types (e.g., `QString`, `QByteArray`) as keys in containers like `QMap` or `QHash`. Use immutable types (e.g., `int`, `enum`, `QVariant`) instead to avoid issues with key integrity.

```cpp
// ✅ Correct
QMap<int, QString> idToNameMap;

// ❌ Wrong
QMap<QString, QString> nameToValueMap;
```

## Detaching temporary objects

Avoid unnecessary detaching of temporary Qt objects, which can lead to performance issues.

```cpp
// Qt uses implicit sharing, so the returned list's element aren't actually copied until a non-const operation is performed on it.
[[nodiscard]] QList<SomeType> MyClass::getList()
{   
    return m_list;
}

// ✅ Correct
QList<SomeType> list = getList(); // No unnecessary detach

// ❌ Wrong
SomeType list = getList().first(); // Triggers deep-copy of all elements
```

## `QString` and `std::string` handling

Prefer `QString` for string handling in Qt applications. Avoid using `std::string` unless interfacing with non-Qt libraries. 

```cpp
QPointer<QLabel> myLabel = new QLabel(nullptr);

// ✅ Correct
QString greeting("Hello, World!");
myLabel->setText(greeting);

// ❌ Wrong
std::string greeting("Hello, World!");
myLabel->setText(greeting);
```

## Literals and string formatting

Use `QStringLiteral` for string literals to optimize performance and memory usage.

```cpp
// ✅ Correct
QString title = QStringLiteral("My Application");
// ❌ Wrong
QString title("My Application");
```

## Memory management

Rely on Qt's parent-child memory management system for `QObject` derived classes. Avoid manual deletion of Qt objects that have a parent.

```cpp
// ✅ Correct
QWidget* parentWidget = new QWidget();
QWidget* childWidget = new QWidget(parentWidget); // parent-child relationship
delete parentWidget; // No need to manually delete childWidget, parentWidget will handle it

// ❌ Wrong
QWidget* parentWidget = new QWidget();
QWidget* childWidget = new QWidget(parentWidget);
delete childWidget; // Avoid manual deletion, can lead to double deletion
```

## Use of `QVariant`

Use `QVariant` for storing values of different types in a single container, especially when dealing with Qt's model/view framework.

```cpp
// ✅ Correct
QVariant value = 42; // Storing an integer
int intValue = value.toInt(); // Retrieving the integer value
// ❌ Wrong
int intValue = static_cast<int>(value); // Avoid direct casting, use QVariant methods
```

## Threading with Qt

When implementing multithreading in Qt applications, prefer using `QThread` and related classes over standard threading libraries.

```cpp
// ✅ Correct
class Worker : public QObject
{
Q_OBJECT

public slots:
    void slotDoWork(const QString& _parameter) 
    {
        QString result;
        /* ... here is the expensive or blocking operation ... */
        emit signalResultReady(result);
    }

signals:
    void signalResultReady(const QString& _result);
};

class Controller : public QObject
{
Q_OBJECT

public:
    explicit Controller(QObject* _parent = nullptr) : QObject(_parent)
    {
        Worker *worker = new Worker();
        worker->moveToThread(&m_thread);
        connect(&m_thread, &QThread::finished, worker, &QObject::deleteLater);
        connect(this, &Controller::signalOperate, worker, &Worker::slotDoWork);
        connect(worker, &Worker::signalResultReady, this, &Controller::slotHandleResults);
        m_thread.start();
    }
    
    ~Controller() override
    {
        m_thread.quit();
        m_thread.wait();
    }

public slots:
    void slotHandleResults(const QString& _result)
    {
        // Handle the result
    };

signals:
    void signalOperate(const QString& _parameter);

private:
    QThread m_thread;
};

// ❌ Wrong
std::thread myThread([&](const QString& _parameter)
{
    // Thread code here
}, _parameter);
myThread.join();
``` 

## Use of `Q_OBJECT` macro

Ensure that any class that defines signals, slots, or properties includes the `Q_OBJECT` macro in its declaration.

```cpp
// ✅ Correct
class MyClass : public QObject 
{
Q_OBJECT

public:
    explicit MyClass(QObject* _parent = nullptr) : QObject(_parent) 
    {
    }
signals:
    void mySignal();
public slots:
    void mySlot();
};  

// ❌ Wrong
class MyClass : public QObject 
{


public:
    explicit MyClass(QObject* _parent = nullptr) : QObject(_parent) 
    {
    }
signals:
    void mySignal();
public slots:
    void mySlot();
};
``` 

## Use of the `qDeleteAll` function

Avoid calling `.keys()` or `.values()` on Qt containers when using `qDeleteAll`, as this can lead to unnecessary temporary container creation.

```cpp
QMap<QString, QObject*> objectMap { ... };
// ✅ Correct
qDeleteAll(objectMap); // Directly deletes all QObject pointers in the map

// ❌ Wrong
qDeleteAll(objectMap.values()); // Creates temporary list of values
```

## For range loops with Qt containers

When iterating over Qt containers using range-based for loops, if the container is not modified during iteration, prefer using `const auto&` to avoid unnecessary copies.

```cpp
QList<QString> stringList { ... };
// ✅ Correct
for (const auto& str : stringList)
{
    // Use str, no unnecessary copies
}

// ❌ Wrong
for (auto str : stringList)
{
    // Use str, unnecessary copies of each element
}
```

## Use of `Q_DECLARE_METATYPE` 

When using custom types with `QVariant`, signals, or slots, ensure to declare the type with `Q_DECLARE_METATYPE` and register it with `qRegisterMetaType`.

```cpp
// ✅ Correct
#include <QMetaType>        
struct MyCustomType 
{
    int value;
};
Q_DECLARE_METATYPE(MyCustomType)
qRegisterMetaType<MyCustomType>("MyCustomType");

// ❌ Wrong
struct MyCustomType
{
    int value;
};
// Missing Q_DECLARE_METATYPE and qRegisterMetaType
```

## Use of `QSharedPointer` and `QScopedPointer`

When smart pointers are necessary for Qt objects, prefer using `QSharedPointer` and `QScopedPointer` over STL smart pointers to ensure compatibility with Qt's memory management.

```cpp
// ✅ Correct
QSharedPointer<QObject> sharedPtr(new QObject());
QScopedPointer<QObject> scopedPtr(new QObject());

// ❌ Wrong
std::shared_ptr<QObject> sharedPtr(new QObject());
std::unique_ptr<QObject> scopedPtr(new QObject());
```

## Use of `Q_ENUM` and `Q_FLAG`

When defining enumerations or flags that will be used in Qt's meta-object system, use the `Q_ENUM` and `Q_FLAG` macros to enable features like QVariant conversion and signal-slot communication.

```cpp
// ✅ Correct
class MyClass : public QObject 
{
Q_OBJECT

public:
    enum MyEnum 
    {
        Value1,
        Value2,
        Value3
    };
    Q_ENUM(MyEnum)
};

// ❌ Wrong
class MyClass : public QObject
{
Q_OBJECT

public:
    enum MyEnum
    {
        Value1,
        Value2,
        Value3          
    };
    // Missing Q_ENUM macro
};
```

## `Q_ENUMS` macro usage

Avoid using the deprecated `Q_ENUMS` macro. Always use `Q_ENUM` instead for better type safety and functionality.

```cpp
// ✅ Correct
class MyClass : public QObject
{
Q_OBJECT
public:
    enum MyEnum
    {
        Value1,
        Value2,
        Value3
    };
    Q_ENUM(MyEnum)
};

// ❌ Wrong
class MyClass : public QObject
{
Q_OBJECT
public:
    enum MyEnum
    {
        Value1,
        Value2,
        Value3
    };
    Q_ENUMS(MyEnum) // Deprecated, avoid using
};
```

## Use of `QTimer` for periodic tasks

When implementing periodic tasks in Qt applications, prefer using `QTimer` over manual thread management or sleep functions.

```cpp
// ✅ Correct
QTimer* timer = new QTimer(this);
connect(timer, &QTimer::timeout, this, &MyClass::onTimeout);
timer->start(1000); // 1 second interval    

// ❌ Wrong
while (true)
{
    // Perform task
    QThread::sleep(1); // Avoid blocking the main thread
}
```

## UTC Datetime 

When the current UTC datetime is needed always use `QDateTime::currentDateTimeUtc()` instead of `QDateTime::currentDateTime()`.

```cpp
// ✅ Correct
QDateTime utcDateTime = QDateTime::currentDateTimeUtc();

// ❌ Wrong
QDateTime localDateTime = QDateTime::currentDateTime().toUTC();
```

## Checking file existence

When checking for file existence, prefer using `QFileInfo::exists()` static version over `QFile::exists()` for better performance and additional file information.

```cpp
// ✅ Correct
if (QFileInfo::exists(filePath))
{
    // File exists
}

// ❌ Wrong
QFile file(filePath);
if (file.exists())
{
    // File exists
}
```

## `QString::left` usage

If the string isn't empty, prefer using `QString::at(0)` over `QString::left(1)` to access the first character of a `QString`: The later form is more expensive, as it deep-copies the string.

```cpp
// ✅ Correct
if (!myString.isEmpty())
{
    QChar firstChar = myString.at(0);
}   
// ❌ Wrong
if (!myString.isEmpty())
{
    QChar firstChar = myString.left(1).at(0);
}
```

## `QString::arg` usage

When formatting strings with multiple arguments, prefer not using chained `QString::arg()` calls to avoid unnecessary temporary objects.

```cpp
static const QString stringTemplate = QStringLiteral("Name: %1, Age: %2, City: %3");
// ✅ Correct
QString formattedString = stringTemplate.arg(name, age, city);

// ❌ Wrong
QString formattedString = stringTemplate.arg(name).arg(age).arg(city); 
```

## `QStringRef` usage

When a copy of a substring is not needed, prefer using `QStringRef` to avoid unnecessary allocations.

```cpp
QString myString = QStringLiteral("Hello, World!");
// ✅ Correct
QStringRef subStringRef(&myString, 0, 5); // "Hello"    

// ❌ Wrong
QString subString = myString.mid(0, 5); // "Hello", creates a new QString
```
