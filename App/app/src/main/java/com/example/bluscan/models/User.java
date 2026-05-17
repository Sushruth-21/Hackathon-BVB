package com.example.bluscan.models;

public class User {
    int id;
    String name;
    String studentId;
    String email;
    String role;

    public User(int id, String name, String studentId, String email, String role) {
        this.id = id;
        this.name = name;
        this.studentId = studentId;
        this.email = email;
        this.role = role;
    }

    // Getters
    public int getId() { return id; }
    public String getName() { return name; }
    public String getStudentId() { return studentId; }
    public String getEmail() { return email; }
    public String getRole() { return role; }
}