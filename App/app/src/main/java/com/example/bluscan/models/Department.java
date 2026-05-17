package com.example.bluscan.models;

public class Department {
    int id;
    String name;
    int teacherId;

    public Department(int id, String name, int teacherId) {
        this.id = id;
        this.name = name;
        this.teacherId = teacherId;
    }

    // Getters
    public int getId() { return id; }
    public String getName() { return name; }

    @Override
    public String toString() {
        return name; // This is important for the ArrayAdapter
    }
}