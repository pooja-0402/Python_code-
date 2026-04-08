import java.util.Scanner;

public class JarProblem {
    public static void main(String[] args) {
        int n = 10, k = 5;
        Scanner sc = new Scanner(System.in);
        
        if (sc.hasNextInt()) {
            int ordered = sc.nextInt();
            if (ordered >= 1 && ordered <= n) {
                System.out.println("NUMBER OF CANDIES SOLD : " + ordered);
                int remaining = n - ordered;
                if (remaining <= k) {
                    remaining = n; // Refilled
                }
                System.out.println("NUMBER OF CANDIES AVAILABLE : " + remaining);
            } else {
                System.out.println("INVALID INPUT");
                System.out.println("NUMBER OF CANDIES AVAILABLE : " + n);
            }
        } else {
            System.out.println("INVALID INPUT");
        }
    }
}