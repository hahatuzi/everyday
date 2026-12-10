package a03object;

import java.io.FileReader;
import java.io.IOException;

public class ReadDemo {
    public static void main(String[] args) throws IOException {
        FileReader fr = new FileReader("D://wch//新建 DOC 文档.doc");
        char[] chars = new char[10];
        int len;

        while ((len = fr.read(chars)) != -1) {
            System.out.println(new String(chars, 0, len));
        }
        fr.close();
    }
}
