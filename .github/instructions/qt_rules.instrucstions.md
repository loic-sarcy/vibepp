# C++/Qt programming rules and code review guidelines

> **Audience**: Experienced C++/Qt developers and AI code agents.
> **Scope**: C++/Qt coding style, best practices, and mandatory rules.
> **Source**: 📚[Eliis Programming Rules](https://eliis.atlassian.net/wiki/spaces/DEV/pages/100434629/Programming+Rules)

---


### Usage of `QML` and `Qt Quick`

Never use `QML` and `Qt Quick` for UI development in new projects. Use `Qt Widgets` unless there is a specific requirement for `QML`.
`Qt Widgets` provides a more stable and mature framework for desktop applications.

```cpp
// ✅ Correct
#include <QApplication>
#include <QWidget>
int main(int argc, char *argv[]) 
{
    QApplication app(argc, argv);
    QWidget window;
    window.show();
    return app.exec();
}

// ❌ Wrong
#include <QGuiApplication>
#include <QQmlApplicationEngine>
int main(int argc, char *argv[])
{
    QGuiApplication app(argc, argv);
    QQmlApplicationEngine engine;
    engine.load(QUrl(QStringLiteral("qrc:/main.qml")));
    return app.exec();
}
```

## Signal-slot connections

Use the compile-time checked syntax version of `QObject::connect`, never the Qt4 macros (📚 **Reference**: [Qt New Signal Slot Syntax](https://wiki.qt.io/New_Signal_Slot_Syntax))

```cpp
// ✅ Correct
connect(sender, &Sender::signalABC, receiver, &Receiver::slotXYZ);

// ❌ Wrong
connect(sender, SIGNAL(signalABC()), receiver, SLOT(slotXYZ()));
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
    MyClass(QObject* parent = nullptr) : QObject(parent) 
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
    MyClass(QObject* parent = nullptr) : QObject(parent) 
    {
    }
signals:
    void mySignal();
public slots:
    void mySlot();
};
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
