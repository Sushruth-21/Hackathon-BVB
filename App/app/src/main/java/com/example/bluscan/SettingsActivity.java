package com.example.bluscan;

import android.os.Bundle;
import android.widget.Button;
import android.widget.EditText;
import android.widget.Toast;

import com.example.bluscan.models.User;

public class SettingsActivity extends BaseMenuActivity {

    private EditText etName, etStudentId, etNewPassword;
    private Button btnSaveChanges;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_settings);

        etName = findViewById(R.id.etSettingsName);
        etStudentId = findViewById(R.id.etSettingsStudentId);
        etNewPassword = findViewById(R.id.etSettingsNewPassword);
        btnSaveChanges = findViewById(R.id.btnSaveChanges);

        loadUserData();

        btnSaveChanges.setOnClickListener(v -> saveChanges());
    }

    private void loadUserData() {
        User currentUser = dbHelper.getUserById(authManager.getUserId());
        if (currentUser != null) {
            etName.setText(currentUser.getName());
            etStudentId.setText(currentUser.getStudentId());
        }
    }

    private void saveChanges() {
        String name = etName.getText().toString().trim();
        String studentId = etStudentId.getText().toString().trim();
        String newPassword = etNewPassword.getText().toString().trim();

        if (name.isEmpty() || studentId.isEmpty()) {
            Toast.makeText(this, "Name and ID cannot be empty", Toast.LENGTH_SHORT).show();
            return;
        }

        int rowsAffected = dbHelper.updateUser(authManager.getUserId(), name, studentId, newPassword);

        if (rowsAffected > 0) {
            // Update the session data as well
            authManager.updateSession(name, studentId);
            Toast.makeText(this, "Changes saved successfully", Toast.LENGTH_SHORT).show();
            finish();
        } else {
            Toast.makeText(this, "Failed to save changes", Toast.LENGTH_SHORT).show();
        }
    }
}