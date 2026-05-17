package com.example.bluscan.helpers;

import android.content.ContentValues;
import android.content.Context;
import android.database.Cursor;
import android.database.sqlite.SQLiteDatabase;
import android.database.sqlite.SQLiteOpenHelper;

import com.example.bluscan.models.Department;
import com.example.bluscan.models.User;

import java.util.ArrayList;

public class DatabaseHelper extends SQLiteOpenHelper {

    private static final String DATABASE_NAME = "bluscan.db";
    private static final int DATABASE_VERSION = 2;

    // Users Table
    public static final String TABLE_USERS = "users";
    public static final String COLUMN_USER_ID = "_id";
    public static final String COLUMN_USER_NAME = "name";
    public static final String COLUMN_USER_STUDENT_ID = "student_id";
    public static final String COLUMN_USER_EMAIL = "email";
    public static final String COLUMN_USER_PASSWORD = "password";
    public static final String COLUMN_USER_ROLE = "role";

    private static final String CREATE_TABLE_USERS = "CREATE TABLE " + TABLE_USERS + "("
            + COLUMN_USER_ID + " INTEGER PRIMARY KEY AUTOINCREMENT,"
            + COLUMN_USER_NAME + " TEXT,"
            + COLUMN_USER_STUDENT_ID + " TEXT,"
            + COLUMN_USER_EMAIL + " TEXT UNIQUE,"
            + COLUMN_USER_PASSWORD + " TEXT,"
            + COLUMN_USER_ROLE + " TEXT"
            + ")";

    // Departments Table
    public static final String TABLE_DEPARTMENTS = "departments";
    public static final String COLUMN_DEPT_ID = "_id";
    public static final String COLUMN_DEPT_NAME = "name";
    public static final String COLUMN_DEPT_TEACHER_ID = "teacher_id";

    private static final String CREATE_TABLE_DEPARTMENTS = "CREATE TABLE " + TABLE_DEPARTMENTS + "("
            + COLUMN_DEPT_ID + " INTEGER PRIMARY KEY AUTOINCREMENT,"
            + COLUMN_DEPT_NAME + " TEXT,"
            + COLUMN_DEPT_TEACHER_ID + " INTEGER,"
            + "FOREIGN KEY(" + COLUMN_DEPT_TEACHER_ID + ") REFERENCES " + TABLE_USERS + "(" + COLUMN_USER_ID + ")"
            + ")";

    // Attendance Table
    public static final String TABLE_ATTENDANCE = "attendance";
    public static final String COLUMN_ATTENDANCE_ID = "_id";
    public static final String COLUMN_ATTENDANCE_DEPT_ID = "department_id";
    public static final String COLUMN_ATTENDANCE_STUDENT_NAME = "student_name";
    public static final String COLUMN_ATTENDANCE_STUDENT_ID = "student_id";
    public static final String COLUMN_ATTENDANCE_TIMESTAMP = "timestamp";

    private static final String CREATE_TABLE_ATTENDANCE = "CREATE TABLE " + TABLE_ATTENDANCE + "("
            + COLUMN_ATTENDANCE_ID + " INTEGER PRIMARY KEY AUTOINCREMENT,"
            + COLUMN_ATTENDANCE_DEPT_ID + " INTEGER,"
            + COLUMN_ATTENDANCE_STUDENT_NAME + " TEXT,"
            + COLUMN_ATTENDANCE_STUDENT_ID + " TEXT,"
            + COLUMN_ATTENDANCE_TIMESTAMP + " INTEGER,"
            + "FOREIGN KEY(" + COLUMN_ATTENDANCE_DEPT_ID + ") REFERENCES " + TABLE_DEPARTMENTS + "(" + COLUMN_DEPT_ID + ")"
            + ")";

    public DatabaseHelper(Context context) {
        super(context, DATABASE_NAME, null, DATABASE_VERSION);
    }

    @Override
    public void onCreate(SQLiteDatabase db) {
        db.execSQL(CREATE_TABLE_USERS);
        db.execSQL(CREATE_TABLE_DEPARTMENTS);
        db.execSQL(CREATE_TABLE_ATTENDANCE);
    }

    @Override
    public void onUpgrade(SQLiteDatabase db, int oldVersion, int newVersion) {
        db.execSQL("DROP TABLE IF EXISTS " + TABLE_ATTENDANCE);
        db.execSQL("DROP TABLE IF EXISTS " + TABLE_DEPARTMENTS);
        db.execSQL("DROP TABLE IF EXISTS " + TABLE_USERS);
        onCreate(db);
    }

    // --- User Methods ---

    public long addUser(String name, String studentId, String email, String password, String role) {
        SQLiteDatabase db = this.getWritableDatabase();
        ContentValues values = new ContentValues();
        values.put(COLUMN_USER_NAME, name);
        values.put(COLUMN_USER_STUDENT_ID, studentId);
        values.put(COLUMN_USER_EMAIL, email);
        values.put(COLUMN_USER_PASSWORD, password); // Note: Store hashed password in production
        values.put(COLUMN_USER_ROLE, role);
        long id = db.insert(TABLE_USERS, null, values);
        db.close();
        return id;
    }

    public User checkUser(String email, String password) {
        SQLiteDatabase db = this.getReadableDatabase();
        Cursor cursor = db.query(TABLE_USERS,
                new String[]{COLUMN_USER_ID, COLUMN_USER_NAME, COLUMN_USER_STUDENT_ID, COLUMN_USER_EMAIL, COLUMN_USER_ROLE},
                COLUMN_USER_EMAIL + "=? AND " + COLUMN_USER_PASSWORD + "=?",
                new String[]{email, password}, null, null, null);

        if (cursor != null && cursor.moveToFirst()) {
            User user = new User(
                    cursor.getInt(0),
                    cursor.getString(1),
                    cursor.getString(2),
                    cursor.getString(3),
                    cursor.getString(4)
            );
            cursor.close();
            db.close();
            return user;
        }
        if (cursor != null) {
            cursor.close();
        }
        db.close();
        return null;
    }

    public User getUserById(int userId) {
        SQLiteDatabase db = this.getReadableDatabase();
        Cursor cursor = db.query(TABLE_USERS,
                new String[]{COLUMN_USER_ID, COLUMN_USER_NAME, COLUMN_USER_STUDENT_ID, COLUMN_USER_EMAIL, COLUMN_USER_ROLE},
                COLUMN_USER_ID + "=?",
                new String[]{String.valueOf(userId)}, null, null, null);

        if (cursor != null && cursor.moveToFirst()) {
            User user = new User(
                    cursor.getInt(0),
                    cursor.getString(1),
                    cursor.getString(2),
                    cursor.getString(3),
                    cursor.getString(4)
            );
            cursor.close();
            db.close();
            return user;
        }
        if (cursor != null) {
            cursor.close();
        }
        db.close();
        return null;
    }

    public int updateUser(int userId, String name, String studentId, String newPassword) {
        SQLiteDatabase db = this.getWritableDatabase();
        ContentValues values = new ContentValues();
        values.put(COLUMN_USER_NAME, name);
        values.put(COLUMN_USER_STUDENT_ID, studentId);
        if (newPassword != null && !newPassword.isEmpty()) {
            values.put(COLUMN_USER_PASSWORD, newPassword);
        }
        int rows = db.update(TABLE_USERS, values, COLUMN_USER_ID + " = ?", new String[]{String.valueOf(userId)});
        db.close();
        return rows;
    }

    // --- Department Methods ---

    public long addDepartment(String name, int teacherId) {
        SQLiteDatabase db = this.getWritableDatabase();
        ContentValues values = new ContentValues();
        values.put(COLUMN_DEPT_NAME, name);
        values.put(COLUMN_DEPT_TEACHER_ID, teacherId);
        long id = db.insert(TABLE_DEPARTMENTS, null, values);
        db.close();
        return id;
    }

    public ArrayList<Department> getDepartments(int teacherId) {
        ArrayList<Department> departments = new ArrayList<>();
        SQLiteDatabase db = this.getReadableDatabase();
        Cursor cursor = db.query(TABLE_DEPARTMENTS,
                new String[]{COLUMN_DEPT_ID, COLUMN_DEPT_NAME, COLUMN_DEPT_TEACHER_ID},
                COLUMN_DEPT_TEACHER_ID + "=?",
                new String[]{String.valueOf(teacherId)}, null, null, null);

        if (cursor.moveToFirst()) {
            do {
                Department dept = new Department(
                        cursor.getInt(0),
                        cursor.getString(1),
                        cursor.getInt(2)
                );
                departments.add(dept);
            } while (cursor.moveToNext());
        }
        cursor.close();
        db.close();
        return departments;
    }

    // --- Attendance Methods ---

    public long addAttendanceRecord(int departmentId, String studentName, String studentId, long timestamp) {
        SQLiteDatabase db = this.getWritableDatabase();
        ContentValues values = new ContentValues();
        values.put(COLUMN_ATTENDANCE_DEPT_ID, departmentId);
        values.put(COLUMN_ATTENDANCE_STUDENT_NAME, studentName);
        values.put(COLUMN_ATTENDANCE_STUDENT_ID, studentId);
        values.put(COLUMN_ATTENDANCE_TIMESTAMP, timestamp);
        long id = db.insert(TABLE_ATTENDANCE, null, values);
        db.close();
        return id;
    }

    public Cursor getAttendanceForDepartment(int departmentId) {
        SQLiteDatabase db = this.getReadableDatabase();
        return db.query(TABLE_ATTENDANCE,
                new String[]{COLUMN_ATTENDANCE_STUDENT_NAME, COLUMN_ATTENDANCE_STUDENT_ID, COLUMN_ATTENDANCE_TIMESTAMP},
                COLUMN_ATTENDANCE_DEPT_ID + "=?",
                new String[]{String.valueOf(departmentId)}, null, null, COLUMN_ATTENDANCE_TIMESTAMP + " DESC");
    }
}