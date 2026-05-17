package com.example.bluscan.models;

import java.util.Objects;

public class ScannedStudent {
    String name;
    String id;
    int rssi;
    long lastSeen;

    public ScannedStudent(String name, String id, int rssi, long lastSeen) {
        this.name = name;
        this.id = id;
        this.rssi = rssi;
        this.lastSeen = lastSeen;
    }

    // Getters
    public String getName() { return name; }
    public String getId() { return id; }
    public int getRssi() { return rssi; }
    public long getLastSeen() { return lastSeen; }

    // Setters
    public void setRssi(int rssi) { this.rssi = rssi; }
    public void setLastSeen(long lastSeen) { this.lastSeen = lastSeen; }

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (o == null || getClass() != o.getClass()) return false;
        ScannedStudent that = (ScannedStudent) o;
        return Objects.equals(id, that.id); // Unique based on ID
    }

    @Override
    public int hashCode() {
        return Objects.hash(id);
    }
}