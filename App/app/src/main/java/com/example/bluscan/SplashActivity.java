package com.example.bluscan;

import android.content.Intent;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;

import androidx.appcompat.app.AppCompatActivity;

import com.example.bluscan.helpers.AuthManager;

public class SplashActivity extends AppCompatActivity {

    private AuthManager authManager;
    private static final int SPLASH_DELAY = 2000; // 2 seconds

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_splash);

        authManager = new AuthManager(this);

        new Handler(Looper.getMainLooper()).postDelayed(() -> {
            if (authManager.isLoggedIn()) {
                // User is logged in, check role
                String role = authManager.getUserRole();
                if ("STUDENT".equals(role)) {
                    startActivity(new Intent(SplashActivity.this, AdvertiserActivity.class));
                } else if ("TEACHER".equals(role)) {
                    startActivity(new Intent(SplashActivity.this, TeacherDashboardActivity.class));
                } else {
                    // Fallback to login if role is null or invalid
                    startActivity(new Intent(SplashActivity.this, LoginActivity.class));
                }
            } else {
                // User is not logged in
                startActivity(new Intent(SplashActivity.this, LoginActivity.class));
            }
            finish();
        }, SPLASH_DELAY);
    }
}