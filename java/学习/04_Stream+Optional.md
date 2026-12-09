## Stream API
  > stream结合了lambda的优点，简化数组和集合的操作。用**声明式**方式处理集合，像流水线一样过滤、转换、汇总：
  ### 1.1 使用步骤
  - 获取stream对象
  - 使用中间方法处理数据
  - 使用终结方法处理数据
  ### 1.2 如何获取stream对象
  - 单列集合：Collection中的默认方法stream
  - 数组：Array.stream(arr)
  - 双列集合：不能直接获取
  - 零散数据：Sream.of(1,2,3,4,5)
  ```java
    int arr = {1,2,3,4,5}
    Array.stream(arr).forEach(s -> System.out.println(s))
    Sream.of(1,2,3,4,5).forEach(s -> System.out.println(s))
    List<String> result = names.stream()           // 1. 创建流
          .filter(n -> n.startsWith("T"))        // 2. 中间操作：过滤
          .map(String::toUpperCase)              //    中间操作：转换
          .sorted()                              //    中间操作：排序
          .collect(Collectors.toList());         // 3. 终端操作：收集结果
  // [TOM, TONY]
  ```
  ### 1.3 常见方法
  - **中间操作**（`filter`、`map`、`sorted`、`distinct`、`limit` 等）：返回新流，**惰性执行**。
  - **终端操作**（`collect`、`forEach`、`count`、`reduce`、`anyMatch` 等）：触发真正执行，**流只能用一次**。

  ### 1.4 更多例子：
  ```java
    ArrayList<Integer> list = new ArrayList<>();
    list.addAll(list, 1,2,3,4,5,6,7)
    list.stream().filter(n -> n % 2 == 0).forEach(n -> System.out.println(n))
    int sum = List.of(1, 2, 3, 4).stream().mapToInt(Integer::intValue).sum();
    // 分组：按首字母分组
    Map<Character, List<String>> group =
          names.stream().collect(Collectors.groupingBy(n -> n.charAt(0)));
  ```
  ### 1.5 并行流
  **并行流** `list.parallelStream()` 可利用多核，但要注意线程安全和实际收益，不要滥用。