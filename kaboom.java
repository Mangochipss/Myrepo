 
import java.util.ArrayList;
import java.util.Scanner;
import java.io.*;

public class kaboom {

    static ArrayList<String> records = new ArrayList<>();
    static Scanner sc = new Scanner(System.in);

    static String fileName = "students.txt";

    public static void main(String[] args) {

          

        int choice;

        do {
            System.out.println("\n===== STUDENT RECORD SYSTEM =====");
            System.out.println("[1] Add New Record");
            System.out.println("[2] View Records");
            System.out.println("[3] Search Record");
            System.out.println("[4] Exit");
            System.out.print("Enter your choice: ");

            choice = sc.nextInt();
            sc.nextLine();

            switch (choice) {
                case 1:
                    addRecord();
                    break;

                case 2:
                    viewRecord();
                    break;

                case 3:
                    searchRecord();
                    break;

                case 4:
                    System.out.println("Thank you for using the system!");
                    break;

                default:
                    System.out.println("Invalid choice! Try again.");
            }

        } while (choice != 4);
    }

    // ADD NEW RECORD
    public static void addRecord() {

        System.out.print("Enter Student ID: ");
        String id = sc.nextLine();

        // Check duplicate ID
        for (String record : records) {
            String[] data = record.split("\\|");

            if (data[0].equals(id)) {
                System.out.println("Student ID already exists!");
                return;
            }
        }

        System.out.print("Enter Student Name: ");
        String name = sc.nextLine();

        System.out.print("Enter Age: ");
        String age = sc.nextLine();

        System.out.print("Enter Course: ");
        String course = sc.nextLine();

        String record = id + "|" + name + "|" + age + "|" + course;

        records.add(record);

        saveToFile();

        System.out.println("Record added successfully!");
    }

    // VIEW ALL RECORDS
    public static void viewRecord() {

        if (records.isEmpty()) {
            System.out.println("No records found!");
            return;
        }

        System.out.println("\n===== STUDENT RECORDS =====");

        for (String record : records) {

            String[] data = record.split("\\|");

            System.out.println("--------------------------");
            System.out.println("Student ID: " + data[0]);
            System.out.println("Name: " + data[1]);
            System.out.println("Age: " + data[2]);
            System.out.println("Course: " + data[3]);
        }
    }

    // SEARCH RECORD
    public static void searchRecord() {

        System.out.print("Enter Student ID to search: ");
        String searchID = sc.nextLine();

        boolean found = false;

        for (String record : records) {

            String[] data = record.split("\\|");

            if (data[0].equals(searchID)) {

                System.out.println("\n===== RECORD FOUND =====");
                System.out.println("Student ID: " + data[0]);
                System.out.println("Name: " + data[1]);
                System.out.println("Age: " + data[2]);
                System.out.println("Course: " + data[3]);

                found = true;
                break;
            }
        }

        if (!found) {
            System.out.println("Record not found!");
        }
    }

    // SAVE RECORDS TO FILE
    public static void saveToFile() {

        try {
            FileWriter writer = new FileWriter(fileName);

            for (String record : records) {
                writer.write(record + "\n");
            }

            writer.close();

        } catch (IOException e) {
            System.out.println("Error saving records!");
        }
    }

    // LOAD RECORDS FROM FILE
    public static void loadFromFile() {

        try {
            File file = new File(fileName);

            if (!file.exists()) {
                file.createNewFile();
                return;
            }

            BufferedReader reader = new BufferedReader(
                new FileReader(fileName)
            );

            String line;

            while ((line = reader.readLine()) != null) {
                records.add(line);
            }

            reader.close();

        } catch (IOException e) {
            System.out.println("Error loading records!");
        }
    }
}
