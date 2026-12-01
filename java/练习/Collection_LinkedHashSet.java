import java.util.LinkedHashSet;

public class Collection_LinkedHashSet {
  public static void main(String[] args) {
    Student s1 = new Student("lisa",18);
    Student s2 = new Student("lili",18);
    Student s3 = new Student("lisa",20);

    LinkedHashSet<Student> lhs = new LinkedHashSet<>();
    System.out.println(lhs.add(s1));
    System.out.println(lhs.add(s2));
    System.out.println(lhs.add(s3));
  }
}
