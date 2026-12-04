# Java 知识体系总结（按 Java 知识地图顺序）

> 来源：微信公众号「双越 AI club」文章《前端学全栈系列：Java 知识体系，一篇文章学习所有 Java 知识点》（作者：双越，wangEditor 作者，2026-11-30 发布）
> 原文链接：<https://mp.weixin.qq.com/s/8D_RaRMU483v3YsuEmYAVw>
>
> 本文基于 **Java 17 / 21（LTS）**，目标不是背 API，而是建立一张完整的"知识地图"：知道 Java 有哪些模块、每个模块解决什么问题。文中多处与 TS/JS/Python 做了对比，方便有前端基础的同学理解。

## 目录（按文章末尾"Java 知识地图"顺序组织）

知识地图原文：

```
Java 基础 ──► 面向对象 ──► 集合 / 泛型 / 异常 ──► Lambda / Stream
                │                                      │
                ▼                                      ▼
            注解 / 反射 ──► Spring（IoC / DI / AOP）  I/O ──► 多线程 / 并发
                                   │
                                   ▼
                数据库 / 中间件 / 微服务 / JVM 调优
```

对应本文档章节：

- [Java 知识体系总结（按 Java 知识地图顺序）](#java-知识体系总结按-java-知识地图顺序)
  - [目录（按文章末尾"Java 知识地图"顺序组织）](#目录按文章末尾java-知识地图顺序组织)
- [第 2 站：面向对象](#第-2-站面向对象)
  - [2.1 类与对象基础](#21-类与对象基础)
  - [2.2 访问修饰符与封装](#22-访问修饰符与封装)
  - [2.3 static 关键字](#23-static-关键字)
  - [2.4 继承](#24-继承)
  - [2.5 多态（重载 vs 重写）](#25-多态重载-vs-重写)
  - [2.6 内部类](#26-内部类)
  - [2.7 枚举与 record](#27-枚举与-record)
  - [2.8 Object 类常用方法](#28-object-类常用方法)
  - [2.9 抽象类和接口](#29-抽象类和接口)
  - [2.10 包 package 与 import](#210-包-package-与-import)
- [第 3 站：集合 / 泛型 / 异常](#第-3-站集合--泛型--异常)
  - [3.1 集合体系总览](#31-集合体系总览)
  - [3.2 List / Set / Map / Queue](#32-list--set--map--queue)
  - [3.3 工具类与排序](#33-工具类与排序)
  - [3.4 泛型](#34-泛型)
  - [3.5 异常处理](#35-异常处理)
    - [异常体系](#异常体系)
    - [try / catch / finally / throw / throws](#try--catch--finally--throw--throws)
    - [自定义异常与 try-with-resources](#自定义异常与-try-with-resources)
    - [最佳实践](#最佳实践)
- [第 4 站：Lambda / Stream / Optional](#第-4-站lambda--stream--optional)
  - [Lambda 表达式](#lambda-表达式)
  - [Stream API](#stream-api)
  - [Optional](#optional)
- [第 5 站：I/O 输入输出](#第-5-站io-输入输出)
  - [File、Path 与 Files](#filepath-与-files)
  - [流（Stream）](#流stream)
  - [序列化](#序列化)
  - [NIO（了解）](#nio了解)
- [第 6 站：多线程 / 并发](#第-6-站多线程--并发)
  - [进程与线程](#进程与线程)
  - [创建线程](#创建线程)
  - [线程生命周期与常用操作](#线程生命周期与常用操作)
  - [虚拟线程（Java 21）](#虚拟线程java-21)
  - [并发：线程安全问题](#并发线程安全问题)
  - [同步与锁](#同步与锁)
  - [死锁](#死锁)
  - [线程池](#线程池)
  - [并发工具类与并发集合](#并发工具类与并发集合)
- [第 7 站：注解 / 反射](#第-7-站注解--反射)
  - [注解 Annotation](#注解-annotation)
  - [反射 Reflection](#反射-reflection)
- [第 8 站：Spring（IoC / DI / AOP）](#第-8-站springioc--di--aop)
  - [依赖注入（DI）与控制反转（IoC）](#依赖注入di与控制反转ioc)
  - [AOP（面向切面编程，了解）](#aop面向切面编程了解)
- [第 9 站：数据库 / 中间件 / 微服务 / JVM 调优](#第-9-站数据库--中间件--微服务--jvm-调优)
  - [日期与时间](#日期与时间)
  - [JVM 简介（面试高频）](#jvm-简介面试高频)
  - [构建工具与依赖管理](#构建工具与依赖管理)
  - [日志与单元测试](#日志与单元测试)
  - [后续方向（知识地图的终点）](#后续方向知识地图的终点)
- [附：学习路线建议](#附学习路线建议)

---


# 第 2 站：面向对象

Java 把现实事物抽象成**类（Class）**（模板/图纸），再用类创建**对象（Object）**（具体实例）。

## 2.1 类与对象基础

```java
public class Person {
    // 成员变量（属性）
    private String name;
    private int age;

    // 构造函数：无返回值、名字与类名相同
    public Person(String name, int age) {
        this.name = name;  // this 区分同名的参数和成员变量
        this.age = age;
    }

    // 构造函数重载；this(...) 调用本类另一个构造函数
    public Person(String name) { this(name, 0); }

    // 成员方法（行为）
    public void sayHello() {
        System.out.println("我是" + name + "，今年" + age + "岁");
    }
}

Person p = new Person("张三", 20);  // new 在堆内存创建对象
p.sayHello();
```

要点：

- **默认构造函数**：一个都不写时编译器自动生成无参构造；只要写了任何一个，默认的就没有了。
- **内存模型（简化）**：局部变量和引用在**栈**，`new` 出来的对象在**堆**。
- **初始化块** `{ ... }` 每次创建对象都会执行（用得较少）。

## 2.2 访问修饰符与封装

| 修饰符 | 本类 | 同包 | 子类 | 其他包 |
|---|---|---|---|---|
| `private` | ✅ | ❌ | ❌ | ❌ |
| （默认，不写） | ✅ | ✅ | ❌ | ❌ |
| `protected` | ✅ | ✅ | ✅ | ❌ |
| `public` | ✅ | ✅ | ✅ | ✅ |

**封装**：属性设为 `private`，通过 getter / setter 访问，可在方法里加校验保护数据。实际开发中 getter / setter 通常由 IDE 或 **Lombok**（`@Data`）自动生成。

```java
public void setAge(int age) {
    if (age < 0 || age > 150) throw new IllegalArgumentException("年龄不合法");
    this.age = age;
}
```

## 2.3 static 关键字

`static` 修饰的成员属于**类本身**，不属于某个对象。

- 静态变量：所有对象共享一份；静态代码块：类第一次加载时执行一次；静态方法：用类名直接调用。
- 静态方法里**不能直接访问**非静态成员，也不能用 `this`。
- 典型用法：工具类（`Math.max()`）、常量（`static final`）、单例模式。
- `main` 方法是 `static` 的，因为 JVM 启动时还没有任何对象。

## 2.4 继承

子类通过 `extends` 继承父类，实现代码复用。

```java
public class Dog extends Animal {
    public Dog(String name) {
        super(name);  // 调用父类构造函数，必须写在第一行
    }

    @Override  // 重写父类方法，编译器会检查
    public void eat() {
        super.eat();  // 调用父类实现
        System.out.println(name + " 吃的是骨头");
    }
}
```

要点：

- 类**只能单继承**；所有类都（直接或间接）继承自 **`Object`**。
- `final` 修饰的类不能被继承（如 `String`），`final` 方法不能被重写。
- 创建子类对象时，**先执行父类构造函数，再执行子类构造函数**。

## 2.5 多态（重载 vs 重写）

**同一个行为，不同对象表现不同**。前提：继承（或实现接口）+ 方法重写 + 父类引用指向子类对象。

```java
Animal a = new Dog("旺财");  // 向上转型
a.eat();                     // 动态绑定，执行 Dog 重写后的 eat()
// a.bark();                 // 编译错误：Animal 类型看不到 bark

// Java 16+ 模式匹配
if (a instanceof Dog d) {
    d.bark();
}
```

多态的价值：面向**父类/接口**编程，运行时可替换任意子类，如 `public void feed(Animal animal)` 传 Dog、Cat 都可以。

| 对比项 | 重载（Overload） | 重写（Override） |
|---|---|---|
| 位置 | 同一个类中 | 子类与父类之间 |
| 方法名 | 相同 | 相同 |
| 参数 | **必须不同** | **必须相同** |
| 绑定时机 | 编译期 | 运行期 |

## 2.6 内部类

定义在另一个类内部的类：**成员内部类**（可访问外部类所有成员）、**静态内部类**（不依赖外部对象，使用最多）、**局部内部类**（方法里）、**匿名内部类**（一次性使用，Java 8 后大多被 Lambda 取代）。

## 2.7 枚举与 record

**枚举 `enum`**：一组固定的常量，比 `int`/`String` 更安全。

```java
public enum Status {
    PENDING("待处理"), DONE("已完成");

    private final String label;
    Status(String label) { this.label = label; }
    public String getLabel() { return label; }
}

Status.valueOf("PENDING");
for (Status st : Status.values()) {}
```

**`record`（Java 16+）**：一行代码声明**不可变数据类**，自动生成构造函数、getter、`equals`、`hashCode`、`toString`。

```java
public record Point(int x, int y) {}
Point p = new Point(1, 2);
p.x();  // 访问器没有 get 前缀
```

> **`record` 和 `HashMap` 的区别**：`record` 字段固定、有类型（编译期确定），表示"有明确结构的数据"；`HashMap` 是动态键值集合。习惯了 JS 随手写 `{ name: "Tom" }` 的话，Java 里应该用 `record` 或普通类，而不是 `HashMap`。

## 2.8 Object 类常用方法

- **`toString()`**：默认 `类名@哈希值`，通常需要重写方便打印调试。
- **`equals(Object o)`**：默认比地址，判断"内容相等"需重写。
- **`hashCode()`**：返回哈希值，用于 `HashMap` / `HashSet`。

> **重要约定：重写 `equals` 必须同时重写 `hashCode`，且 equals 相等的对象 hashCode 必须相同**，否则放进 `HashSet`/`HashMap` 会出现 bug。可用 `Objects.equals()`、`Objects.hash()` 辅助。

## 2.9 抽象类和接口

**抽象类**（`abstract`）：不能直接 `new`，作为"半成品"模板被继承；可包含抽象方法（只有声明）和普通方法。

**接口**（`interface`）：定义**行为规范**（"能做什么"），用 `implements` 实现，一个类可实现**多个**接口。接口变量默认是 `public static final` 常量；Java 8+ 支持 `default` 默认方法和 `static` 方法。

```java
public class Duck implements Flyable, Swimmable {
    @Override public void fly()  { System.out.println("鸭子飞"); }
    @Override public void swim() { System.out.println("鸭子游"); }
}
```

| 对比项 | 抽象类 | 接口 |
|---|---|---|
| 关系 | "是什么"（is-a） | "能做什么"（can-do） |
| 继承 / 实现 | 单继承 | 可多实现 |
| 成员变量 | 可以有普通变量 | 只能是常量 |
| 构造函数 | 有 | 没有 |
| 方法 | 抽象 + 普通方法 | 抽象 + default + static 方法 |

**怎么选**：优先使用接口；需要在多个子类间共享**状态（字段）和部分实现**时才用抽象类。

- **面向接口编程**：变量类型、方法参数尽量写成接口，如 `List<String> list = new ArrayList<>();`，以后换 `LinkedList` 只改右边一处。
- **函数式接口**：只有一个抽象方法的接口，可用 Lambda 实现（见第 4 站）。
- **`sealed`（Java 17+，了解）**：限制哪些类可以继承/实现，如 `public sealed interface Shape permits Circle, Square {}`。

## 2.10 包 package 与 import

- 包用来**组织类、避免重名、控制访问权限**，对应文件夹结构。命名规范：公司域名倒写、全小写，如 `com.example.demo.model`。
- `import java.util.List;` 导入单个类；`import java.util.*;` 导入整个包（不含子包）；`import static java.lang.Math.max;` 静态导入。`java.lang` 包（`String`、`Math`）无需导入。
- 两个包有同名类时其中一个要写**全限定名**（如 `java.util.Date` vs `java.sql.Date`）。
- 一个 `.java` 文件只能有一个 `public` 类，且与文件名同名（TS 一个文件可导出多个）。
- Java 9 引入 **JPMS 模块系统**（`module-info.java`），日常业务开发很少直接接触，了解即可。

---

# 第 3 站：集合 / 泛型 / 异常

## 3.1 集合体系总览

```
Collection（单列集合）
 ├── List     有序、可重复                ArrayList、LinkedList
 ├── Set      无序（或特定顺序）、不重复    HashSet、LinkedHashSet、TreeSet
 └── Queue    队列 / 双端队列             ArrayDeque、PriorityQueue

Map（键值对集合，不属于 Collection）
     HashMap、LinkedHashMap、TreeMap
```

遍历的通用方式：增强 for、Lambda 的 `forEach`、**迭代器 Iterator**（遍历时需要删除元素时用）。

> 在 for-each 里直接调 `list.remove()` 会抛 `ConcurrentModificationException`，要用迭代器的 `remove()` 或 `list.removeIf(...)`。

## 3.2 List / Set / Map / Queue

**ArrayList（动态数组）**：底层是数组，容量不够自动扩容（约 1.5 倍）；**随机访问快**（`get(i)` O(1)），中间插入/删除慢。

| 对比项 | 数组 Array | ArrayList |
|---|---|---|
| 长度 | 固定 | 可动态变化 |
| 元素类型 | 基本类型 / 引用类型 | 只能是引用类型（`int` 要用 `Integer`） |
| 功能 | 只有下标访问 | add / remove / contains 等丰富方法 |
| 获取长度 | `arr.length` | `list.size()` |

**LinkedList（双向链表）**：头尾插入/删除快，按下标访问慢；同时实现 `List` 和 `Deque`，可当队列/栈。**怎么选：绝大多数场景直接用 ArrayList；LinkedList 很少是最佳选择。**

**Set（元素不重复）**：

| 实现类 | 特点 |
|---|---|
| `HashSet` | 基于哈希表，**无序**，增删查很快 |
| `LinkedHashSet` | 在 HashSet 基础上**保持插入顺序** |
| `TreeSet` | 基于红黑树，**自动排序** |

> **去重原理**：`HashSet` 先用 `hashCode()` 定位，再用 `equals()` 判断是否真的重复。自定义类放进 Set 必须正确重写这两个方法。

**Map（键值对，键不重复）**：

| 实现类 | 特点 |
|---|---|
| `HashMap` | 最常用，无序，允许一个 `null` 键，**线程不安全** |
| `LinkedHashMap` | 保持插入顺序 |
| `TreeMap` | 按键排序 |

```java
Map<String, Integer> map = new HashMap<>();
map.put("Tom", 18);
map.put("Tom", 19);              // 键已存在，覆盖旧值
map.getOrDefault("Nobody", 0);   // 0，避免 null

for (Map.Entry<String, Integer> e : map.entrySet()) { ... }
map.forEach((k, v) -> System.out.println(k + " = " + v));
```

> **HashMap 原理（了解）**：底层是**数组 + 链表 / 红黑树**。`put` 时按 `key.hashCode()` 算数组位置，冲突用链表串起来，链表过长（≥ 8）转红黑树。

**Queue / Deque**：

```java
Queue<String> queue = new ArrayDeque<>();  // 队列：先进先出 offer / poll
Deque<Integer> stack = new ArrayDeque<>(); // 当栈用：push / pop
PriorityQueue<Integer> pq = new PriorityQueue<>(); // 优先队列，每次取最小的
```

## 3.3 工具类与排序

```java
Collections.sort(nums);   // 升序
Collections.reverse(nums);

// 不可变集合（Java 9+），修改会抛 UnsupportedOperationException
List<String> fixed = List.of("a", "b");
Map<String, Integer> m = Map.of("a", 1, "b", 2);
```

自定义排序两种方式：

1. 类实现 `Comparable`（自然顺序）：`public int compareTo(Student o) { return Integer.compare(this.score, o.score); }`
2. 传入 `Comparator`（灵活，可临时指定规则）：`students.sort(Comparator.comparingInt((Student s) -> s.score).reversed());`

> `ArrayList`、`HashMap` 都**不是线程安全**的。多线程用 `ConcurrentHashMap`、`CopyOnWriteArrayList` 等（见第 6 站）。

## 3.4 泛型

泛型让你定义类/接口/方法时使用"类型参数"，把类型检查提前到**编译期**，避免强制转换。

```java
// 泛型类：T 是类型参数
public class Box<T> {
    private T value;
    public Box(T value) { this.value = value; }
    public T get() { return value; }
}
Box<String> b1 = new Box<>("hello");

// 泛型方法：类型参数写在返回值前面
public static <T> T first(List<T> list) { return list.get(0); }

// 泛型接口
public interface Repository<T, ID> { T findById(ID id); }
```

常见类型参数命名：`T`（Type）、`E`（Element）、`K`（Key）、`V`（Value）。

**限定类型**：`<T extends Number>` 表示 T 必须是 Number 或其子类。

**通配符**：`List<? extends Number>` 上界（只能读不能写）、`List<? super Integer>` 下界（可写入 Integer）。口诀 **PECS**：Producer Extends, Consumer Super——只取数据用 `extends`，只存数据用 `super`。

**类型擦除与限制**：Java 泛型是**编译期概念**，运行时类型参数会被**擦除**。因此：不能 `new T()`、不能 `new T[]`、不能对基本类型用泛型（`List<int>` ❌ 要用 `List<Integer>`）、不能 `instanceof List<String>`。

## 3.5 异常处理

Java 用异常机制把"正常逻辑"和"错误处理"分开。

### 异常体系

```
Throwable
 ├── Error            严重错误，程序一般无法处理（OutOfMemoryError、StackOverflowError）
 └── Exception
      ├── 受检异常（Checked）   编译器强制要求处理（IOException、SQLException）
      └── RuntimeException     运行时异常（非受检），编译器不强制
            （NullPointerException、ArrayIndexOutOfBoundsException、
              ClassCastException、IllegalArgumentException ……）
```

### try / catch / finally / throw / throws

```java
try {
    int[] arr = new int[2];
    arr[5] = 1;
} catch (ArrayIndexOutOfBoundsException e) {   // 多个 catch：从具体到宽泛
    System.out.println("越界：" + e.getMessage());
} catch (Exception e) {
    e.printStackTrace();
} finally {
    // 无论是否异常都会执行，常用于释放资源
}

// 一个 catch 捕获多种异常（Java 7+）
try { /* ... */ } catch (IOException | InterruptedException e) {}

// throw：方法体内主动抛出异常对象
if (age < 0) throw new IllegalArgumentException("年龄不能为负");

// throws：方法签名上声明"可能抛出，由调用者处理"
public String read(String path) throws IOException { ... }
```

### 自定义异常与 try-with-resources

```java
public class BusinessException extends RuntimeException {
    private final int code;
    public BusinessException(int code, String message) {
        super(message);
        this.code = code;
    }
}
throw new BusinessException(404, "用户不存在");
```

实现了 `AutoCloseable` 的资源（文件流、数据库连接）写在 `try (...)` 里会**自动关闭**，不用手写 `finally`：

```java
try (BufferedReader br = new BufferedReader(new FileReader("a.txt"))) {
    System.out.println(br.readLine());
} catch (IOException e) { e.printStackTrace(); }
```

### 最佳实践

1. **不要吞异常**：空 catch 是大忌，至少记录日志。
2. **能预防就不要捕获**：先判断 `obj != null`，而不是靠 catch NPE。
3. **尽量捕获具体的异常**。
4. **异常链**：包装异常时保留原始原因：`throw new RuntimeException("处理失败", e);`
5. 不要用异常做普通流程控制。

---

# 第 4 站：Lambda / Stream / Optional

## Lambda 表达式

Lambda 是 Java 8 引入的**匿名函数**语法，用来简洁实现"只有一个抽象方法的接口"（**函数式接口**）。

```java
// 以前：匿名内部类
Runnable r1 = new Runnable() { public void run() { System.out.println("hi"); } };

// 现在：Lambda
Runnable r2 = () -> System.out.println("hi");

Comparator<String> c = (a, b) -> a.length() - b.length();
list.forEach(s -> System.out.println(s));
list.removeIf(s -> s.isEmpty());
```

**常用内置函数式接口**：

| 接口 | 方法 | 作用 |
|---|---|---|
| `Function<T, R>` | `R apply(T t)` | 输入 T，返回 R |
| `Predicate<T>` | `boolean test(T t)` | 判断条件 |
| `Consumer<T>` | `void accept(T t)` | 消费，无返回值 |
| `Supplier<T>` | `T get()` | 提供值，无输入 |

**方法引用**：Lambda 的更简写 `类名::方法名`，如 `list.forEach(System.out::println)`、`map(String::toUpperCase)`。

**变量捕获**：Lambda 里使用的外部局部变量必须是 **final 或事实上不可变（effectively final）**。

## Stream API

用**声明式**方式处理集合，像流水线一样过滤、转换、汇总：

```java
List<String> result = names.stream()           // 1. 创建流
        .filter(n -> n.startsWith("T"))        // 2. 中间操作：过滤
        .map(String::toUpperCase)              //    中间操作：转换
        .sorted()                              //    中间操作：排序
        .collect(Collectors.toList());         // 3. 终端操作：收集结果
// [TOM, TONY]
```

- **中间操作**（`filter`、`map`、`sorted`、`distinct`、`limit` 等）：返回新流，**惰性执行**。
- **终端操作**（`collect`、`forEach`、`count`、`reduce`、`anyMatch` 等）：触发真正执行，**流只能用一次**。

更多例子：

```java
int sum = List.of(1, 2, 3, 4).stream().mapToInt(Integer::intValue).sum();

// 分组：按首字母分组
Map<Character, List<String>> group =
        names.stream().collect(Collectors.groupingBy(n -> n.charAt(0)));
```

> 类比 JS 数组的 `filter / map / reduce`，思路一样，只是多了 `stream()` 和 `collect()` 两步。**并行流** `list.parallelStream()` 可利用多核，但要注意线程安全和实际收益，不要滥用。

## Optional

容器，表示"可能有值也可能没有"，用来**避免 `NullPointerException`**。

```java
Optional<String> opt = Optional.ofNullable(getName());

String name = opt.orElse("匿名");                 // 没有值时的默认值
opt.ifPresent(n -> System.out.println(n));        // 有值才执行
String upper = opt.map(String::toUpperCase).orElse(""); // 链式处理
```

创建：`Optional.of(x)`（x 不能为 null）、`Optional.ofNullable(x)`、`Optional.empty()`。一般用作**方法返回值**，不推荐用作字段或方法参数。

---

# 第 5 站：I/O 输入输出

I/O 指程序和外部（文件、网络、控制台）之间的数据读写。

## File、Path 与 Files

`java.io.File` 是旧 API，**`java.nio.file.Path` + `Files`（NIO.2）更推荐**：

```java
Path path = Path.of("data", "a.txt");

Files.exists(path);
Files.createDirectories(path.getParent());
Files.writeString(path, "你好，Java");   // 写文件（Java 11+）
String content = Files.readString(path); // 读整个文件，默认 UTF-8
List<String> lines = Files.readAllLines(path);
Files.delete(path);

try (var stream = Files.list(Path.of("."))) {  // 遍历目录
    stream.forEach(System.out::println);
}
```

## 流（Stream）

流是数据的"管道"，按方向分输入/输出，按单位分：

| | 输入 | 输出 | 适用 |
|---|---|---|---|
| **字节流** | `InputStream` | `OutputStream` | 任何文件（图片、视频、压缩包） |
| **字符流** | `Reader` | `Writer` | 文本文件，自动处理编码 |

常用实现：`FileInputStream` / `FileOutputStream`、`FileReader` / `FileWriter`，以及**缓冲流**（`BufferedReader`、`BufferedInputStream`）提高读写效率。

```java
// 复制文件（字节流 + 缓冲 + try-with-resources）
try (var in  = new BufferedInputStream(new FileInputStream("src.jpg"));
     var out = new BufferedOutputStream(new FileOutputStream("copy.jpg"))) {
    byte[] buf = new byte[8192];
    int len;
    while ((len = in.read(buf)) != -1) out.write(buf, 0, len);
}

// 按行读取文本
try (BufferedReader br = Files.newBufferedReader(Path.of("a.txt"))) {
    String line;
    while ((line = br.readLine()) != null) System.out.println(line);
}
```

> 读写文本建议明确指定 **UTF-8**，避免乱码。

## 序列化

把对象转成字节（或 JSON 字符串）以便存储、传输：

- **Java 原生序列化**：实现 `Serializable` 接口，用 `ObjectOutputStream` 写出；`transient` 字段不参与序列化。性能和安全性都不理想，现在较少使用。
- **JSON 序列化**：实际开发主流，用 Jackson、Gson 等库，如 `new ObjectMapper().writeValueAsString(obj)`。

## NIO（了解）

NIO 提供 `Channel`、`Buffer`、`Selector`，支持**非阻塞 I/O**，一个线程可管理大量连接，是 Netty 等高性能网络框架的基础。初学者知道"传统 IO 是阻塞的、NIO 支持非阻塞"即可。

---

# 第 6 站：多线程 / 并发

## 进程与线程

- **进程**：操作系统分配资源的基本单位（一个运行中的程序）。
- **线程**：进程内的执行单元，同进程的线程**共享内存**，切换开销小，但也带来线程安全问题。
- 多线程的目的：**充分利用 CPU、提升吞吐量、避免阻塞主流程**。

## 创建线程

```java
// 方式一：继承 Thread（不推荐，占用了唯一的继承名额）
class MyThread extends Thread {
    @Override public void run() { System.out.println("线程运行"); }
}
new MyThread().start();

// 方式二：实现 Runnable（推荐），配合 Lambda 最简洁
Thread t = new Thread(() -> System.out.println("线程运行"));
t.start();

// 方式三：Callable + FutureTask：可以有返回值、能抛异常
Callable<Integer> task = () -> 1 + 1;
FutureTask<Integer> ft = new FutureTask<>(task);
new Thread(ft).start();
ft.get();  // 阻塞等待结果，得到 2
```

> **`start()` 和 `run()` 的区别**：`start()` 才真正开启新线程；直接调 `run()` 只是在当前线程里普通调用方法。

## 线程生命周期与常用操作

生命周期：`NEW` → `RUNNABLE` → `BLOCKED`（等锁）/ `WAITING` / `TIMED_WAITING` → `TERMINATED`。

```java
Thread.sleep(1000);   // 当前线程休眠 1 秒（不释放锁）
t.join();             // 等待线程 t 执行完毕
t.interrupt();        // 发出中断信号（线程需要自己响应）
t.setDaemon(true);    // 守护线程：所有非守护线程结束后 JVM 退出
```

**ThreadLocal**：为每个线程提供**独立的变量副本**，常用于保存当前请求的用户信息；注意用完要 `remove()`，避免内存泄漏。

## 虚拟线程（Java 21）

传统线程是操作系统线程，数量有限、开销大。Java 21 正式引入**虚拟线程**：JVM 管理的轻量级线程，可轻松创建上百万个，适合大量 I/O 阻塞场景，写法几乎不变：

```java
Thread.startVirtualThread(() -> System.out.println("虚拟线程"));

try (var executor = Executors.newVirtualThreadPerTaskExecutor()) {
    executor.submit(() -> System.out.println("任务"));
}
```

## 并发：线程安全问题

经典例子：两个线程各对计数器加 10000 次，结果往往**小于 20000**——`count++` 实际是"读取 → 加一 → 写回"三步，两个线程可能同时读到同一个旧值。问题根源三类：

- **原子性**：操作不可被打断（`count++` 不是原子的）。
- **可见性**：一个线程的修改，别的线程不一定立刻看到（CPU 缓存、指令重排）。
- **有序性**：编译器 / CPU 可能重排指令。

Java 通过 **JMM（Java 内存模型）** 规定规则并提供工具。**`volatile`**：保证**可见性**、禁止指令重排，但**不保证原子性**，适合"一个线程写、其他线程读"的状态标记：`private volatile boolean running = true;`

## 同步与锁

```java
// synchronized：同一时刻只有一个线程能进入被保护代码
public synchronized void inc() { count++; }          // 锁当前对象 this
public void inc2() {
    synchronized (this) { count++; }                 // 同步代码块，范围更小更灵活
}

// ReentrantLock：显式锁，可超时、可中断、可公平。必须在 finally 里解锁
Lock lock = new ReentrantLock();
lock.lock();
try { count++; } finally { lock.unlock(); }

// 原子类与 CAS：无锁化，性能更好
AtomicInteger count = new AtomicInteger();
count.incrementAndGet();  // 线程安全的 ++
```

原子类底层是 **CAS（Compare And Swap）**：比较内存值是否等于预期值，是才更新，否则重试。

**wait / notify**：线程间等待-通知机制，必须在 `synchronized` 里使用；现代开发更常用并发工具类（如 `BlockingQueue`）替代。

## 死锁

两个线程**互相持有对方需要的锁**，谁也不放手，程序永久卡住。

**死锁四个必要条件**：互斥、持有并等待、不可剥夺、循环等待。**破坏任意一个即可避免**：最常用**所有线程按相同顺序获取锁**；或用 `tryLock` 带超时。

**排查**：JDK 自带 `jstack <pid>`，输出会直接提示 `Found one Java-level deadlock`。

## 线程池

频繁创建/销毁线程开销很大，**线程池**可复用线程、控制并发数，是实际开发的标准做法：

```java
ThreadPoolExecutor pool = new ThreadPoolExecutor(
    2,                                  // corePoolSize：核心线程数
    4,                                  // maximumPoolSize：最大线程数
    60, TimeUnit.SECONDS,               // 非核心线程空闲存活时间
    new ArrayBlockingQueue<>(100),      // 任务队列（建议有界）
    Executors.defaultThreadFactory(),   // 线程工厂（可自定义线程名）
    new ThreadPoolExecutor.CallerRunsPolicy()  // 拒绝策略
);
```

**工作流程**：任务提交 → 核心线程没满就新建线程 → 满了进队列 → 队列满了再创建非核心线程直到最大线程数 → 仍放不下触发**拒绝策略**（抛异常 / 调用者自己执行 / 丢弃 / 丢弃最老的）。

> **为什么阿里巴巴规范不建议用 `Executors` 直接创建**：`newFixedThreadPool` 用无界队列，任务堆积可能 OOM；`newCachedThreadPool` 最大线程数几乎无限，可能耗尽资源。
>
> **线程数怎么设**：CPU 密集型约等于 CPU 核数；I/O 密集型可更大（如核数 × 2 或更多），最终靠压测调整。

## 并发工具类与并发集合

| 工具 | 作用 |
|---|---|
| `CountDownLatch` | 一个线程等待其他 N 个线程完成 |
| `CyclicBarrier` | N 个线程互相等待，到齐后一起出发 |
| `Semaphore` | 控制同时访问某资源的线程数（限流） |
| `CompletableFuture` | 异步编程，支持链式组合多个异步任务 |
| `ConcurrentHashMap` | 线程安全的 HashMap，高并发下性能好 |
| `CopyOnWriteArrayList` | 读多写少场景的线程安全 List |
| `BlockingQueue` | 阻塞队列，生产者-消费者模型首选 |

```java
CompletableFuture.supplyAsync(() -> "查询用户")
        .thenApply(s -> s + " -> 处理数据")
        .thenAccept(System.out::println)
        .join();
```

> `CompletableFuture` 的链式调用和 JS 的 `Promise.then()` 非常像。

---

# 第 7 站：注解 / 反射

## 注解 Annotation

注解是以 `@` 开头的**元数据标记**，贴在类、方法、字段、参数上，本身不改变代码逻辑，但可以被**编译器、框架在编译期或运行时读取**从而触发行为。

> 和 TS/Python 装饰器的区别：装饰器是**会执行的函数**；Java 注解只是**标记 + 数据**，逻辑由读取它的框架（借助反射或编译期处理器）实现。

**内置注解**：`@Override`（检查重写）、`@Deprecated`（标记过时）、`@SuppressWarnings`（抑制警告）、`@FunctionalInterface`。

**Spring Boot 中的常用注解**（项目里天天见）：`@SpringBootApplication`、`@RestController`、`@RequestMapping`、`@GetMapping` / `@PostMapping`、`@Autowired`、`@Service` / `@Component` / `@Repository` / `@Controller`、`@Value`、`@Configuration` / `@Bean`、`@RequestBody`、`@Transactional`。

**自定义注解与元注解**：

```java
@Target(ElementType.METHOD)             // 只能用在方法上
@Retention(RetentionPolicy.RUNTIME)     // 保留到运行时，才能被反射读取
@Documented
public @interface Log {
    String value() default "";
}

public class OrderService {
    @Log("创建订单")
    public void create() {}
}
```

- `@Target`：可标注在什么位置；`@Retention`：保留策略（`SOURCE` 仅源码 / `CLASS` 到 class 文件 / `RUNTIME` 运行时可读，框架最常用）。

## 反射 Reflection

**反射**：程序在**运行时**获取类的信息（属性、方法、构造函数、注解），并动态创建对象、调用方法、读写字段，即使成员是 `private` 的。

```java
// 获取 Class 对象的三种方式
Class<?> c1 = Person.class;
Class<?> c2 = new Person("Tom", 18).getClass();
Class<?> c3 = Class.forName("com.example.Person");

// 常用操作
Object obj = clazz.getDeclaredConstructor(String.class, int.class)
                  .newInstance("Tom", 18);      // 创建对象
Method m = clazz.getDeclaredMethod("sayHello");
m.invoke(obj);                                   // 调用方法
Field f = clazz.getDeclaredField("name");
f.setAccessible(true);                           // 打破 private 限制
f.set(obj, "Jerry");
```

**优缺点**：✅ 灵活，是 Spring、MyBatis、JUnit、Jackson 等框架的基石；❌ 性能比直接调用差、破坏封装、编译期无法检查错误。业务代码中**不要滥用**。

**反射 + 注解 = 框架原理**：

```java
for (Method method : OrderService.class.getDeclaredMethods()) {
    if (method.isAnnotationPresent(Log.class)) {
        Log log = method.getAnnotation(Log.class);
        // 框架在这里"读出"注解并执行对应逻辑
    }
}
```

Spring 启动时做的事情本质上类似：**扫描所有类 → 反射检查 `@Service`、`@Controller` 等注解 → 创建对象并管理起来**。

---

# 第 8 站：Spring（IoC / DI / AOP）

## 依赖注入（DI）与控制反转（IoC）

**依赖**：类 A 需要用到类 B。自己 `new` 依赖的问题：想换实现、写测试都很困难。

```java
// ❌ 耦合紧
public class OrderService {
    private UserService userService = new UserService();
}

// ✅ 控制反转：创建对象的控制权交给容器（Spring）
//    依赖注入：容器创建对象时，把依赖的对象自动传进来
@Service
public class OrderService {
    private final UserService userService;
    // 推荐：构造器注入
    public OrderService(UserService userService) {
        this.userService = userService;
    }
}
```

三种注入方式：**构造器注入（推荐）**、setter 注入、字段注入（`@Autowired` 写在字段上，简单但不利于测试）。

**极简 DI 容器原理（理解即可）**：容器创建对象后，遍历字段，发现带 `@Inject` 注解的字段就 `field.set(obj, container.getBean(field.getType()))` 从容器取对象注入。

## AOP（面向切面编程，了解）

`@Transactional`、日志、权限校验等"横切逻辑"，是通过**动态代理**（JDK Proxy 或 CGLIB）在运行时为 Bean 生成代理对象，在方法前后插入额外逻辑实现的。

---

# 第 9 站：数据库 / 中间件 / 微服务 / JVM 调优

这一站每一节都可以单独写一本书，知道"有这个东西、大概干什么用"即可。

## 日期与时间

**不要再用 `java.util.Date` 和 `SimpleDateFormat`**（可变、线程不安全、设计混乱）。Java 8 的 `java.time` 包才是正解，对象**不可变、线程安全**：

```java
LocalDate date = LocalDate.now();                        // 2026-11-12
LocalDateTime dt = LocalDateTime.of(2026, 11, 12, 10, 30);
Instant now = Instant.now();                             // 时间戳（UTC）
ZonedDateTime sg = ZonedDateTime.now(ZoneId.of("Asia/Singapore"));

LocalDate tomorrow = date.plusDays(1);
long days = ChronoUnit.DAYS.between(date, tomorrow);

DateTimeFormatter fmt = DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm:ss");
LocalDateTime parsed = LocalDateTime.parse("2026-11-12 10:30:00", fmt);
```

## JVM 简介（面试高频）

- **内存区域**：**堆（Heap）**存对象，GC 主战场；**虚拟机栈**每线程一个，存方法调用栈帧（局部变量）；**方法区 / 元空间**存类信息、常量、静态变量；还有程序计数器、本地方法栈。
- **类加载机制**：加载 → 链接（验证、准备、解析）→ 初始化；采用**双亲委派模型**。
- **垃圾回收（GC）**：常见思路有标记-清除、标记-复制、标记-整理；堆分**新生代**和**老年代**；常见收集器 G1（默认）、ZGC 等。
- **常见错误**：`OutOfMemoryError`（内存溢出）、`StackOverflowError`（栈溢出，常见于无限递归）。
- **工具入门**：`jps`、`jstack`、`jmap`、`jstat`，以及可视化的 VisualVM、JConsole。

## 构建工具与依赖管理

真实项目用构建工具管理**依赖、编译、测试、打包**：

- **Maven**：`pom.xml` 描述项目，通过"坐标"（`groupId` + `artifactId` + `version`）引入依赖，命令如 `mvn clean package`。
- **Gradle**：Groovy / Kotlin DSL 描述，更灵活，Android 开发标配。

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-web</artifactId>
    <version>3.3.0</version>
</dependency>
```

> 类比前端：Maven / Gradle ≈ `npm / pnpm`，`pom.xml` ≈ `package.json`，Maven 中央仓库 ≈ npm registry。

## 日志与单元测试

- **日志**：不要用 `System.out.println`。使用 **SLF4J**（接口）+ **Logback**（实现），支持日志级别（`TRACE / DEBUG / INFO / WARN / ERROR`）、输出到文件、滚动归档。

```java
private static final Logger log = LoggerFactory.getLogger(UserService.class);
log.info("用户登录：{}", username);
log.error("处理失败", e);
```

- **单元测试**：**JUnit 5** 是事实标准，配合 **Mockito** 模拟依赖对象。

```java
@Test
void testAdd() {
    assertEquals(3, calculator.add(1, 2));
}
```

## 后续方向（知识地图的终点）

1. **数据库**：MySQL + SQL，Java 中用 **JDBC** 访问；进而学习 **MyBatis** 或 **JPA / Hibernate**。
2. **Spring 全家桶**：**Spring Boot**（快速开发）、Spring MVC（Web）、Spring Data、Spring Security。
3. **中间件**：Redis（缓存）、消息队列（Kafka / RabbitMQ）、Nginx。
4. **微服务**：Spring Cloud、Docker、Kubernetes。
5. **进阶**：深入 JVM、并发编程（《Java 并发编程实战》）、设计模式、《Effective Java》。

---

# 附：学习路线建议

学 Java 最大的误区是"先把所有知识点学完再动手"。更好的方式是：**先建立整体地图（即本文），然后边写代码边回头查漏补缺**。

建议路径：**动手写项目**（命令行小工具 → 控制台版管理系统 → Web 项目）→ 数据库 → Spring 全家桶 → 中间件 → 微服务 → 进阶深入。

高频易错点速记：

1. 包装类比较用 `equals`，不用 `==`（-128~127 缓存陷阱）。
2. 金额用 `BigDecimal`，且用字符串构造。
3. 循环拼接字符串用 `StringBuilder`。
4. 重写 `equals` 必须同时重写 `hashCode`。
5. 遍历集合时删除元素用迭代器 `remove()` 或 `removeIf()`，不能直接 `list.remove()`。
6. 多线程共享计数用 `AtomicInteger` 或 `synchronized`。
7. 线程池用 `ThreadPoolExecutor` 显式创建，不用 `Executors`。
8. 日期时间用 `java.time`，不用 `Date` / `SimpleDateFormat`。
