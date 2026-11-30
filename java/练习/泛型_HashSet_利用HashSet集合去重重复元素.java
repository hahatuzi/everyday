import java.util.HashSet;

public class 泛型_HashSet_利用HashSet集合去重重复元素 {
  public static void main(String[] args) {
    // 创建一个存储学生对象的集合，存储多个学生对象
    // 要求：学生对象的变量值相同就认为是同一个对象
    Student s1 = new Student("lisa",18);
    Student s2 = new Student("rose",18);
    Student s3 = new Student("lisa",18);

    HashSet<Student> hs = new HashSet<>();
    System.out.println(hs.add(s1));
    System.out.println(hs.add(s2));
    System.out.println(hs.add(s3));
  }
}
