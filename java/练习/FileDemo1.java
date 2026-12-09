package a03object;

import java.io.File;
import java.io.IOException;
import java.util.HashMap;
import java.util.Map;
import java.util.Set;

public class FileDemo1 {
    public static void main(String[] args) throws IOException {
//        File f1 = new File("D://wch//text.txt");
//        boolean b = f1.createNewFile();
//        System.out.println(b);
        // 创建文件
//        File file = new File("D://wch//aaa");
//        // 如果aaa是存在的，那么此时创建失败
//        file.mkdirs();
        File file = new File("D://test");
        System.out.println(getLen(file));
    }

    public static void findAVI(){
        File[] arr = File.listRoots();
        for(File f : arr){
            findAVI(f);
        }
    }
    public static void findAVI(File src){
        // 进入文件夹src
        File[] files = src.listFiles();
        if (files != null) {
            // 遍历数组，依次得到src里面每一个文件或者文件夹
            for(File file: files){
                if(file.isFile()){
                    String name = file.getName();
                    if(name.endsWith(".avi")){
                        System.out.println(file);
                    }
                } else {
                    // 文件夹进行递归调用
                   findAVI(file);
                }
            }
        }
    }
    private static void delete (File src) {
        File[] files = src.listFiles();
        for(File file:files){
            if (file.isFile()) {
                file.delete();
            } else {
                delete(file);
            }
        }
        // 再删除自己
        src.delete();
    }
    public static long getLen (File src) {
        long len = 0;
        File[] files = src.listFiles();
        for(File file:files){
            if (file.isFile()) {
                len = len + file.length();
            } else {
                len = len + getLen(file);
            }
        }
        return len;
    }
    public static HashMap<String, Integer> getCount (File src) {
        HashMap<String, Integer> hm = new HashMap<>();
        File[] files = src.listFiles();
        for (File file: files) {
            if (file.isFile()) {
                String name = file.getName();
                String[] arr = name.split("\\.");
                if(arr.length >= 2){
                    String endName = arr[arr.length - 1];
                    if(hm.containsKey(endName)){
                        int count = hm.get(endName);
                        count++;
                        hm.put(endName, count);
                    } else {
                        hm.put(endName, 1);
                    }
                }
            } else {
              HashMap<String, Integer> sonMap = getCount(file);
              Set<Map.Entry<String, Integer>> entries = sonMap.entrySet();
              for (Map.Entry<String, Integer> entry: entries){
                  String key = entry.getKey();
                  int value = entry.getValue();
                  if(hm.containsKey(key)){
                      int count = hm.get(key);
                      count = count + value;
                      hm.put(key, count);
                  } else {
                      hm.put(key, value);
                  }
              }
            }
        }
        return hm;
    }
}
