

public class menu {
    // Logic to move zeros to the end
    public static void moveZeroes(int[] arr) {
        int count = 0; 
        int n = arr.length;

        // Move non-zero elements to the front
        for (int i = 0; i < n; i++) {
            if (arr[i] != 0) {
                arr[i] = arr[i]; // No-op for clarity
                arr[count++] = arr[i];
            }
        }

        // Fill remaining positions with zeros
        while (count < n) {
            arr[count++] = 0;
        }
    }

    public static void main(String[] args) {
        // In Java, we use arrays instead of vectors for basic tasks
        int[] packets = {4, 5, 0, 1, 9, 0, 5, 0};
        
        moveZeroes(packets);

        // Print the result
        for (int x : packets) {
            System.out.print(x + " ");
        }
    }
}