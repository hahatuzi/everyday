## 一、集合体系
  ### 1.1 Collection体系概述
  > Collection是一个结构，我们不能直接创建它的对象。只能创建它实现类的对象，比如ArrayList.
  > Collection是List，Set和Queue的**父接口**。**List**集合添加的元素是**有序，可重复，有索引的**。**Set**添加的是**无序的，不重复的，无索引的**
  - Collection
    - List
      - ArrayList
      - LinkedList
    - Set
      - TreeSet
      - HashSet
        - LinkedHashSet
  ### 1.2 Collection集合的方法
  |  方法                   	|作用	                                |返回值   |
  |boolean add(E e)          	|添加单个元素，成功返回 true          |	boolean |
  |boolean remove(Object o)		|删除指定元素（找到第一个匹配的）   	|	boolean |
  |void clear()	             	|清空集合所有元素，集合对象本身还在 	|	void    |
  |boolean contains(Object o)	|判断是否包含该元素，底层是equals方法 | boolean |
  |boolean isEmpty()	      	|判断集合是否为空（size=0）         	|	boolean |
  |int size()	              	|获取集合中元素个数	                	| int     |
    ```java
      package com.collection;

      import java.util.ArrayList;
      import java.util.Collection;

      public class A01_Collection {
          public static void main(String[] args){
              Collection<String> col = new ArrayList<>();
              col.add("a");
              col.add("b");
              col.add("c");
              System.out.println(col);
              col.remove("b");
              boolean res = col.contains("b");
              System.out.println(res);
          }
      }
    ```
    ### 1.3 Collection的遍历方式
    |  遍历方法   	|Collection	  |List    |
    |迭代器         |             |	boolean |
    |列表迭代器     |            	|	boolean |
    |增强for       	|            	|	void    |
    |Lambda表达式	  |             | boolean |
    |普通for循环	  |            	|	boolean |
      #### (1)迭代器：
      - 如果当前位置没有元素，还要强行获取，会报NoSuchElementException
      - 迭代器遍历完毕，指针不会复位
      - 循环中只能用一次next方法
      - 迭代器遍历时，不能用集合的方法进行增加或者删除
        ```java
          package com.collection;
          import java.util.ArrayList;
          import java.util.Collection;
          import java.util.Iterator;

          public class A01_Collection {
            public static void main(String[] args){
                Collection<String> col = new ArrayList<>();
                col.add("a");
                col.add("b");
                col.add("c");
                Iterator<String> it = col.iterator();
                while(it.hasNext()){
                    String str = it.next();
                    System.out.println(str);
                }
            }
          }
        ```
      #### (2)增强for
      > 修改增强for中的变量，不会改变集合中原本的数据。
        ```java
          for (String s:col){
            s = 'qq';
          }
        ```
      #### (3)forEach
---
  ### 1.4 List集合
  - **void add(int index, E elemnt)**:在指定位置插入指定的元素
  - **E remove(int index)**,在调用方法的时候，如果方法出现了重载现象，优先调用实参和形参一致的那个方法
  - **E set(int index, E element)**,修改指定索引处的元素，返回被修改的元素
  - **E get(int index)**,返回指定索引处的元素
    #### List集合的遍历方式
    - 迭代器遍历:遍历的时候可以删除元素
    - 列表迭代器：遍历的时候可以添加元素
    - 增强for
    - lambda表达式
    - 普通for
      ```java
        package com.collection;
        import java.util.ArrayList;
        import java.util.List;

        public class A02_Collection {
            public static void main(String[] args){
                List<Integer> list = new ArrayList<>();
                list.add(1);
                list.add(2);
                list.add(3);
                list.remove(1);
                System.out.print(list);// [1, 3]
                // 手动将基本数据类型的1转为Integer类型
                Integer i = Integer.valueOf(2);
                list.remove(i);

                // 第一种：迭代器遍历
                Iterator<String> it = list.iterator();
                while(it.hasNext()){
                  string str = it.next();
                  System.out.println(str);
                }
                // 第二种：增强for
                for(String s : list){
                  System.out.println(s);
                }
                // 第三种：Lambda表达式
                list.forEach(s -> System.out.println(s));
                // 第四种：普通for循环
                for (int i = 0; i < list.size(); i++){
                  String s = list.get(i);
                  System.out.println(s);
                }
                // 第五种：列表迭代器
                ListIterator<String> it = list.listIterator()
                while(it.hasNext()){
                  String str = it.next();
                  System.out.println(str);
                }
            }
        }
      ```
  ### 1.5 ArrayList集合
  #### ArrayList集合的底层原理
  - 利用空参创建的集合，在底层创建 一个默认长度为0的数组
  - 添加第一个元素时，底层会创建一个新的长度为10的数组
  - 存满时，会扩容1.5倍
  - 如果一次添加多个元素，1.5倍还放不下，则新创建数组的长度以实际为准
  ### LinkedList集合
  > 底层是双链表，查询慢，首尾操作快
  - plulic void addFirst(E e)
  - plulic void addLast(E e)
  - plulic void getFirst(E e)
  - plulic void getLast(E e)
  - plulic void removeFirst(E e)
  - plulic void removeLast(E e)
    ```java
      private static class Node<E> {
        E item;
        Node<E> next;
        Node<E> prev;
        Node(Node<E> prev, E element, Node<E> next){
          this.item = element;
          this.prev = prev;
          this.next = next;
        }
      }
      private class Itr implements Iterator<E>{
        int cursor;
        int lastRet = 1;
        int expectedModCount = modCount;

        Itr () {}
        public boolean hasNext(){
          return cursor != size;
        }
        public E next () {
          checkForComodification () {};
          <!-- 记录当前指针的索引位置 -->
          int i = cursor; 
          if (i >= size) 
            throw new NoSuchElementException();
          Object[] elementData = ArrayList.this.elementData
          if (i >= elementData.length)
            throw new ConcurrentModificationException();
          cursor = i +1;
          return (E) elementData[lastRet = i];
        }
      }
    ```

## 二、Set
  > Set是无序，不重复，无索引的，Set集合的方法基本上和Collection一致
  ### HashSet
  > 底层采用哈希表存储数据。HashSet没有索引，hashCode确定数据存储在哪个位置
  > 创建一个默认长度16，默认加载因子0.75的数组，数组名table
  > 判断当前位置是否为null,如果是null直接存入，否则使用equals比较属性值
  > JDK8以后，链表长度超过8且数组长度≥64时，自动转换为红黑树
  #### HashSet的几个问题
  - HashSet为什么存和取的顺序不一样？
  - HashSet为什么没有索引？
  - HashSet是利用什么机制保证数据去重的？
  ```java
    HashSet<String> hm =  new HashSet()
  ```
  #### LinkedHashSet
  > 有序，不重复，无索引。底层仍然是哈希表，但是每个元素额外多了一个双链表的机制记录存储的顺序
  - 如果有数据去重，默认使用HashSet,如果要求去重且存取有序，才使用LinkedHashSet
  ### TreeSet
  > 默认规则：对于数值类型Integer,Double,默认按照从小到大的顺序排序。对于字符，字符串类型：按照字符在ASCII码表中的数字升序进行排序
  #### TreeSet的排序方式
  - 方式一：默认的排序规则/自然排序：Student对象实现Comparable接口,重写里面的抽象方法，再指定比较规则。
  - 方式二：比较器排序：创建TreeSet对象的时候，传递比较器Comparator指定规则
  ```java
    // 方式一：
    @Override
    public int compareTo(Student o){
      // 修改排序的规则，this表示当前要添加的元素，o表示已经在红黑树存在的元素
      // 负数表示要添加的元素是小的，存左边。正数存右边。0表示要添加的元素已经存在，舍弃。
      return this.getAge() - 0.getAge();
    }
    // 方式二：
    TreeSet<String> ts = new TreeSet<>((o1, o2)->{
      int i = o1.length() - o2.length();
      i = i == 0 ? o1.compareTo(o2) : i;
      return i;
    })

    ts.add("c");
    ts.add("cf");
    ts.add("cff");
    System.out.println(ts);
  ```

## 三、泛型
  > java中的泛型是**伪泛型**，只有编译的时候有效，添加的时候仍然是Object类型,只有使用的时候会强转为指定的泛型。和ts不同。
  > 泛型中不能写基本数据类型,只能支持引用数据类型
  > 指定泛型的具体类型后，传递数据时，可以传入该类类型或者其子类类型。
  > 如果不写泛型，类型默认是Object
  > 泛型的好处：统一数据类型，把运行时期的问题提前到了编译期间，避免了强制类型转换可能出现的异常
  ### 泛型类
  ```java
    package com.collection;
    import java.util.Arrays;

    public class MyArrayList<E> {
      Object[] obj = new Object[10];
      int size;
      /*
      E：表示是不确定的类型，该类型在类名后面已经定义过了
      e:形参的名字，变量名
      */
      public boolean add(E e){
          obj[size] = e;
          size++;
          return true;
      }
      public E get(int index){
          return (E)obj[index];
      }
      @Override
      public String toString () {
          return Arrays.toString(obj);
      }
    }
    MyArrayList<String> list = new MyArrayList<>();
    list.add("a");
    list.add("b");
 

  ```
  ### 泛型方法
  ```java
    package a04generator;
    import java.util.ArrayList;
    public class ListUtil {
        private ListUtil(){}
        public static<E> void addAll(ArrayList<E> list, E e1, E e2){
            list.add(e1);
            list.add(e2);
        }
    }
  ```
  ### 泛型接口
  ```java
  public interface List <E>{

  }
  ```

## 四、Map
  > Map（键值对集合，不属于 Collection）,包括HashMap、LinkedHashMap、TreeMap
  > Map是双列集合的顶层接口。HashMap和Link
  ### 4.1 双列集合的特点
  - 双列集合一次需要存键值对，键值对在JAVA中叫做Entry对象
  - 键不能重复，值可以重复
  ### 4.2 map的常用方法
  - V put(K key, V value)添加元素
  - V remove
  ```java
    Map<String, String> m = new HashMap<>();
    m.put("001", "lisa");
  ```
  ### 4.3 map的遍历
  - 遍历方式一：通过键找值
  - 遍历方式二：通过键值对对象进行遍历
  - 遍历方式三：Lambda表达式
    ```java
      // 遍历方式一：
      Set<String> keys = map.keySet();
      for (String key: keys) {
        String value = map.get(key);
        System.out.println(key + "=" + value);
      }
      // 遍历方式二：
      Set<Map.Entry<String, String>> entries  = map.entrySet();
      for (Map.Entry<String, String> entry: entries) {
        String key = entry.getKey();
        String value = entry.getValue();
        System.out.println(key + "=" + value);
      }
      // 遍历方式三： 
      map.forEach((String key, String value) ->{
        System.out.println(key + '=' + value)
      })
    ```
  ### 4.4 HashMap
  > 底层是哈希表结构，依赖hashCode方法和equals方法保证键唯一。
  > 如果键名存储的是自定义对象，需要重写hashCode和equals
  ```java
    HashMap<Student, String> hm = new HashMap<>()
    Student s1 = new Student("lisa",20);
    Student s2 = new Student("jennie",20);
    hm.put(s1, "泰国");
    hm.put(s2, "韩国");
    // 遍历集合
    Set<Student> keys = hm.keySet();
    for (Student key: keys) {
      String value = hm.get(key);
      System.out.println(key + "=" + value);
    }
    // 
    Set<Map.Entry<Student, String>> entries = hm.entrySet();
    for (Map.Entry<Student, String> entry: entries) {
      Student key = entry.getKey();
      String value = entry.getValue();
    }
    // 
    hm.forEach((student, s) -> System.out.println(student + "=" + s))
  ```
  ### 4.5 LinkedHashMap
  > 由键决定：**有序，不重复，无索引**。底层仍然是哈希表，只是每个键值对元素又额外多了一个双链表的机制记录存储的顺序
  ```java
    LinkedHashMap<String, Integer> lhm = new LinkedHashMap<>();
  ```
  ### 4.6 TreeMap
  > TreeMap的底层和TreeSet一样，都是红黑树结构,**不重复，无索引，可排序**
  ```java
    TreeMap<Integer, String> tm = new TreeMap<>(new Comparator<Integer(){
      @Override
      public int compare (Integer o1, Integer 02) {
        return o1 - o2;
      }
    }>);
    tm.put(5, "可口可乐")
    tm.put(4,"雪碧")
    System.println(tm);
  ```
    #### TreeMap的两种排序方式
    - 方式一：实现Comparable接口，接口比较规则
    - 方式二：创建集合时传递Comparator比较器对象，指定比较规则
  ### 4.7 HashMap的源码

## 五、Collections
  > java.util.Collections是集合的工具类
  - public static <T> boolean addAll(Collection<T> c, T... elements):批量添加元素
  - public static void shuffle(List<?> list):打乱List集合元素的顺序