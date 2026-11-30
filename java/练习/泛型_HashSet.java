import java.util.HashSet;

public class 泛型_HashSet {
  public static void main(String[] args) {

    Student s1 = new Student("lisa",18);
    Student s2 = new Student("lili",20);
    HashSet<Student> hs = new HashSet<>();
    hs.add(s1);
    hs.add(s2);
  }
}
