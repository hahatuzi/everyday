import java.util.TreeSet;

public class Collection_TreeSet {
  public static void main(String[] args) {
    Student s1 = new Student("lisa",18);
    Student s2 = new Student("lili",18);
    Student s3 = new Student("lisa",20);

    TreeSet<Student> ts = new TreeSet<>();
    ts.add(s1);
    ts.add(s2);
    ts.add(s3);

    // 创建5个学生，总分排序：优先级总分，语文，数学，英语
    Student s1 = new Student2()
  }
}
