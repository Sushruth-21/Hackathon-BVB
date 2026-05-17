package com.example.bluscan;

import android.Manifest;
import android.bluetooth.BluetoothAdapter;
import android.bluetooth.BluetoothManager;
import android.bluetooth.le.AdvertiseCallback;
import android.bluetooth.le.AdvertiseData;
import android.bluetooth.le.AdvertiseSettings;
import android.bluetooth.le.BluetoothLeAdvertiser;
import android.content.pm.PackageManager;
import android.os.Build;
import android.os.Bundle;
import android.os.ParcelUuid;
import android.util.Log;
import android.widget.Button;
import android.widget.TextView;
import android.widget.Toast;

import androidx.activity.result.ActivityResultLauncher;
import androidx.activity.result.contract.ActivityResultContracts;
import androidx.core.content.ContextCompat;

import java.nio.charset.StandardCharsets;
import java.util.UUID;

public class AdvertiserActivity extends BaseMenuActivity {

    private static final String TAG = "AdvertiserActivity";
    // The Service UUID we will advertise
    private static final ParcelUuid SERVICE_UUID = new ParcelUuid(UUID.fromString("0000180D-0000-1000-8000-00805F9B34FB"));

    private TextView tvUserInfo, tvAdvertiseStatus;
    private Button btnToggleAdvertise;

    private BluetoothLeAdvertiser advertiser;
    private boolean isAdvertising = false;
    private String advertisementPayload = "";

    // Permission Launcher
    private final ActivityResultLauncher<String[]> requestPermissionLauncher =
            registerForActivityResult(new ActivityResultContracts.RequestMultiplePermissions(), result -> {
                if (result.get(Manifest.permission.BLUETOOTH_ADVERTISE) == Boolean.TRUE &&
                        result.get(Manifest.permission.BLUETOOTH_CONNECT) == Boolean.TRUE) {
                    Log.i(TAG, "Permissions granted. Starting advertisement.");
                    startAdvertising();
                } else {
                    Log.w(TAG, "Permissions denied.");
                    tvAdvertiseStatus.setText("Status: Permissions Denied");
                    Toast.makeText(this, "Bluetooth permissions are required to advertise.", Toast.LENGTH_LONG).show();
                }
            });

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_advertiser);

        tvUserInfo = findViewById(R.id.tvUserInfo);
        tvAdvertiseStatus = findViewById(R.id.tvAdvertiseStatus);
        btnToggleAdvertise = findViewById(R.id.btnToggleAdvertise);

        String name = authManager.getUserName();
        String id = authManager.getUserStudentId();
        advertisementPayload = name + ":" + id;
        tvUserInfo.setText("Name: " + name + "\nID: " + id);

        btnToggleAdvertise.setOnClickListener(v -> toggleAdvertising());

        // Initialize Bluetooth
        BluetoothManager manager = (BluetoothManager) getSystemService(BLUETOOTH_SERVICE);
        BluetoothAdapter adapter = manager.getAdapter();
        if (adapter == null || !adapter.isEnabled()) {
            Toast.makeText(this, "Bluetooth is not available or not enabled.", Toast.LENGTH_LONG).show();
            btnToggleAdvertise.setEnabled(false);
            tvAdvertiseStatus.setText("Status: Bluetooth unavailable");
        } else {
            advertiser = adapter.getBluetoothLeAdvertiser();
        }
    }

    private void toggleAdvertising() {
        if (isAdvertising) {
            stopAdvertising();
        } else {
            checkAndRequestPermissions();
        }
    }

    private void checkAndRequestPermissions() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
            // Android 12+
            if (ContextCompat.checkSelfPermission(this, Manifest.permission.BLUETOOTH_ADVERTISE) != PackageManager.PERMISSION_GRANTED ||
                    ContextCompat.checkSelfPermission(this, Manifest.permission.BLUETOOTH_CONNECT) != PackageManager.PERMISSION_GRANTED) {
                requestPermissionLauncher.launch(new String[]{
                        Manifest.permission.BLUETOOTH_ADVERTISE,
                        Manifest.permission.BLUETOOTH_CONNECT
                });
            } else {
                startAdvertising();
            }
        } else {
            // Android 11 and below (permissions are granted at install time)
            startAdvertising();
        }
    }

    private void startAdvertising() {
        if (advertiser == null) {
            Log.e(TAG, "Advertiser is null");
            tvAdvertiseStatus.setText("Status: Error");
            return;
        }

        AdvertiseSettings settings = new AdvertiseSettings.Builder()
                .setAdvertiseMode(AdvertiseSettings.ADVERTISE_MODE_LOW_LATENCY)
                .setTxPowerLevel(AdvertiseSettings.ADVERTISE_TX_POWER_MEDIUM)
                .setConnectable(false)
                .build();

        AdvertiseData data = new AdvertiseData.Builder()
                .setIncludeDeviceName(false)
                .addServiceUuid(SERVICE_UUID)
                .addServiceData(SERVICE_UUID, advertisementPayload.getBytes(StandardCharsets.UTF_8))
                .build();

        // Permissions check for startAdvertising
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
            if (ContextCompat.checkSelfPermission(this, Manifest.permission.BLUETOOTH_ADVERTISE) != PackageManager.PERMISSION_GRANTED) {
                tvAdvertiseStatus.setText("Status: Missing Permission");
                return;
            }
        }

        advertiser.startAdvertising(settings, data, advertiseCallback);
    }

    private void stopAdvertising() {
        // Permissions check for stopAdvertising
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
            if (ContextCompat.checkSelfPermission(this, Manifest.permission.BLUETOOTH_ADVERTISE) != PackageManager.PERMISSION_GRANTED) {
                tvAdvertiseStatus.setText("Status: Missing Permission");
                return;
            }
        }

        if (advertiser != null) {
            advertiser.stopAdvertising(advertiseCallback);
            Log.i(TAG, "Advertising stopped.");
        }
        isAdvertising = false;
        tvAdvertiseStatus.setText("Status: Stopped");
        btnToggleAdvertise.setText("Start Advertising");
        // Change button color to green
        btnToggleAdvertise.setBackgroundResource(R.drawable.btn_circle_green);
    }

    private final AdvertiseCallback advertiseCallback = new AdvertiseCallback() {
        @Override
        public void onStartSuccess(AdvertiseSettings settingsInEffect) {
            super.onStartSuccess(settingsInEffect);
            Log.i(TAG, "Advertising started successfully.");
            isAdvertising = true;
            tvAdvertiseStatus.setText("Status: Advertising");
            btnToggleAdvertise.setText("Stop Advertising");
            // Change button color to red
            btnToggleAdvertise.setBackgroundResource(R.drawable.btn_circle_red);
        }

        @Override
        public void onStartFailure(int errorCode) {
            super.onStartFailure(errorCode);
            Log.e(TAG, "Advertising failed to start: " + errorCode);
            isAdvertising = false;
            tvAdvertiseStatus.setText("Status: Failed (" + errorCode + ")");
        }
    };

    @Override
    protected void onPause() {
        super.onPause();
        if (isAdvertising) {
            stopAdvertising();
        }
    }
}