package a03object;

import java.io.BufferedWriter;
import java.io.FileWriter;
import java.io.IOException;

public class BufferedStreamDemo2 {
    public static void main(String[] args) throws IOException {
        BufferedWriter bw = new BufferedWriter(new FileWriter("D://wch//新建 DOC 文档1.doc", true));
        bw.write("123");
        bw.newLine();
        bw.write("abc");
        bw.close();
    }
}
