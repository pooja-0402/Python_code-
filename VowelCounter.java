public class VowelCounter {
    public static void main(String[] args) {
        String s = "education".toLowerCase();
        int vowels = 0;
        int consonants = 0;

        // String मधील प्रत्येक कॅरेक्टरवर लूप चालवण्यासाठी
        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);

            // केवळ अक्षरे (a-z) आहेत का ते तपासण्यासाठी
            if (Character.isLetter(ch)) {
                // स्वर (Vowels) आहेत का ते तपासण्यासाठी
                if (ch == 'a' || ch == 'e' || ch == 'i' || ch == 'o' || ch == 'u') {
                    vowels++;
                } else {
                    consonants++;
                }
            }
        }

        System.out.println("Vowels: " + vowels);
        System.out.println("Consonants: " + consonants);
    }
}