import java.util.Scanner;

public class Base17 {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.next();
        try {
            // Integer.parseInt(string, radix) handles the conversion
            long decimalValue = Long.parseLong(s, 17);
            System.out.println(decimalValue);
        } catch (Exception e) {
            System.out.println("Invalid Input");
        }
    }
}