package com.example.bluscan;

import android.content.Intent;
import android.os.Bundle;
import android.widget.Button;
import android.widget.EditText;
import android.widget.TextView;
import android.widget.Toast;

import androidx.appcompat.app.AppCompatActivity;

import com.example.bluscan.helpers.AuthManager;
import com.example.bluscan.helpers.DatabaseHelper;
import com.example.bluscan.models.User;

public class LoginActivity extends AppCompatActivity {

    private EditText etEmail, etPassword;
    private Button btnLogin;
    private TextView tvRegisterLink;
    private DatabaseHelper dbHelper;
    private AuthManager authManager;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_login);

        dbHelper = new DatabaseHelper(this);
        authManager = new AuthManager(this);

        // If user is already logged in, redirect them
        if (authManager.isLoggedIn()) {
            redirectToDashboard();
            return;
        }

        etEmail = findViewById(R.id.etEmail);
        etPassword = findViewById(R.id.etPassword);
        btnLogin = findViewById(R.id.btnLogin);
        tvRegisterLink = findViewById(R.id.tvRegisterLink);

        btnLogin.setOnClickListener(v -> loginUser());
        tvRegisterLink.setOnClickListener(v ->
                startActivity(new Intent(LoginActivity.this, RegisterActivity.class))
        );
    }

    private void loginUser() {
        String email = etEmail.getText().toString().trim();
        String password = etPassword.getText().toString().trim();

        if (email.isEmpty() || password.isEmpty()) {
            Toast.makeText(this, "Please fill all fields", Toast.LENGTH_SHORT).show();
            return;
        }

        User user = dbHelper.checkUser(email, password);

        if (user != null) {
            authManager.createLoginSession(
                    user.getId(),
                    user.getName(),
                    user.getStudentId(),
                    user.getEmail(),
                    user.getRole()
            );
            Toast.makeText(this, "Login Successful", Toast.LENGTH_SHORT).show();
            redirectToDashboard();
        } else {
            Toast.makeText(this, "Invalid email or password", Toast.LENGTH_SHORT).show();
        }
    }

    private void redirectToDashboard() {
        String role = authManager.getUserRole();
        if ("STUDENT".equals(role)) {
            startActivity(new Intent(LoginActivity.this, AdvertiserActivity.class));
        } else if ("TEACHER".equals(role)) {
            startActivity(new Intent(LoginActivity.this, TeacherDashboardActivity.class));
        }
        finish();
    }
}