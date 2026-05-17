package com.example.bluscan;

import android.Manifest;
import android.bluetooth.BluetoothAdapter;
import android.bluetooth.BluetoothManager;
import android.bluetooth.le.BluetoothLeScanner;
import android.bluetooth.le.ScanCallback;
import android.bluetooth.le.ScanFilter;
import android.bluetooth.le.ScanResult;
import android.bluetooth.le.ScanSettings;
import android.content.ContentValues;
import android.content.pm.PackageManager;
import android.database.Cursor;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.os.ParcelUuid;
import android.provider.MediaStore;
import android.util.Log;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.ListView;
import android.widget.TextView;
import android.widget.Toast;

import androidx.activity.result.ActivityResultLauncher;
import androidx.activity.result.contract.ActivityResultContracts;
import androidx.appcompat.app.AlertDialog;
import androidx.core.content.ContextCompat;

import com.example.bluscan.adapters.StudentListAdapter;
import com.example.bluscan.helpers.DatabaseHelper;
import com.example.bluscan.models.ScannedStudent;

import java.io.IOException;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;
import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Date;
import java.util.HashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.UUID;

public class ScannerActivity extends BaseMenuActivity {

    private static final String TAG = "ScannerActivity";
    private static final ParcelUuid SERVICE_UUID = new ParcelUuid(UUID.fromString("0000180D-0000-1000-8000-00805F9B34FB"));

    private BluetoothLeScanner scanner;
    private boolean isScanning = false;
    private int departmentId;
    private String departmentName;

    private TextView tvDepartmentName, tvScanStatus;
    private Button btnToggleScan, btnExportCSV, btnAddManually;
    private ListView lvScannedStudents;

    private ArrayList<ScannedStudent> scannedStudentList;
    private Map<String, ScannedStudent> scannedStudentMap;
    private StudentListAdapter studentAdapter;

    // Permission Launcher
    private final ActivityResultLauncher<String[]> requestPermissionLauncher =
            registerForActivityResult(new ActivityResultContracts.RequestMultiplePermissions(), result -> {
                boolean allGranted = true;
                for (Boolean granted : result.values()) {
                    allGranted = allGranted && granted;
                }

                if (allGranted) {
                    Log.i(TAG, "Permissions granted. Starting scan.");
                    startScan();
                } else {
                    Log.w(TAG, "Permissions denied.");
                    tvScanStatus.setText("Status: Permissions Denied");
                    Toast.makeText(this, "Bluetooth & Location permissions are required to scan.", Toast.LENGTH_LONG).show();
                }
            });

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_scanner);

        departmentId = getIntent().getIntExtra("DEPARTMENT_ID", -1);
        departmentName = getIntent().getStringExtra("DEPARTMENT_NAME");

        if (departmentId == -1) {
            Toast.makeText(this, "Error: Invalid Department", Toast.LENGTH_SHORT).show();
            finish();
            return;
        }

        tvDepartmentName = findViewById(R.id.tvDepartmentName);
        tvScanStatus = findViewById(R.id.tvScanStatus);
        btnToggleScan = findViewById(R.id.btnToggleScan);
        btnExportCSV = findViewById(R.id.btnExportCSV);
        btnAddManually = findViewById(R.id.btnAddManually);
        lvScannedStudents = findViewById(R.id.lvScannedStudents);

        tvDepartmentName.setText("Department: " + departmentName);

        scannedStudentList = new ArrayList<>();
        scannedStudentMap = new HashMap<>();
        studentAdapter = new StudentListAdapter(this, scannedStudentList);
        lvScannedStudents.setAdapter(studentAdapter);

        // Initialize Bluetooth
        BluetoothManager manager = (BluetoothManager) getSystemService(BLUETOOTH_SERVICE);
        BluetoothAdapter adapter = manager.getAdapter();
        if (adapter == null || !adapter.isEnabled()) {
            Toast.makeText(this, "Bluetooth is not available or not enabled.", Toast.LENGTH_LONG).show();
            btnToggleScan.setEnabled(false);
            tvScanStatus.setText("Status: Bluetooth unavailable");
        } else {
            scanner = adapter.getBluetoothLeScanner();
        }

        btnToggleScan.setOnClickListener(v -> toggleScan());
        btnExportCSV.setOnClickListener(v -> exportAttendanceToCSV());
        btnAddManually.setOnClickListener(v -> showManualAddDialog());
    }

    private void toggleScan() {
        if (isScanning) {
            stopScan();
        } else {
            checkAndRequestPermissions();
        }
    }

    private void checkAndRequestPermissions() {
        List<String> permissionsToRequest = new ArrayList<>();
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
            // Android 12+
            if (ContextCompat.checkSelfPermission(this, Manifest.permission.BLUETOOTH_SCAN) != PackageManager.PERMISSION_GRANTED) {
                permissionsToRequest.add(Manifest.permission.BLUETOOTH_SCAN);
            }
            if (ContextCompat.checkSelfPermission(this, Manifest.permission.BLUETOOTH_CONNECT) != PackageManager.PERMISSION_GRANTED) {
                permissionsToRequest.add(Manifest.permission.BLUETOOTH_CONNECT);
            }
        } else {
            // Android 11 and below
            if (ContextCompat.checkSelfPermission(this, Manifest.permission.ACCESS_FINE_LOCATION) != PackageManager.PERMISSION_GRANTED) {
                permissionsToRequest.add(Manifest.permission.ACCESS_FINE_LOCATION);
            }
        }

        if (!permissionsToRequest.isEmpty()) {
            requestPermissionLauncher.launch(permissionsToRequest.toArray(new String[0]));
        } else {
            startScan();
        }
    }

    private void startScan() {
        if (scanner == null) {
            Log.e(TAG, "Scanner is null");
            tvScanStatus.setText("Status: Error");
            return;
        }

        // Clear previous scan results
        scannedStudentList.clear();
        scannedStudentMap.clear();
        studentAdapter.notifyDataSetChanged();

        ScanFilter filter = new ScanFilter.Builder()
                .setServiceUuid(SERVICE_UUID)
                .build();
        List<ScanFilter> filters = Collections.singletonList(filter);

        ScanSettings settings = new ScanSettings.Builder()
                .setScanMode(ScanSettings.SCAN_MODE_LOW_LATENCY)
                .build();

        // Check permissions before starting scan
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
            if (ContextCompat.checkSelfPermission(this, Manifest.permission.BLUETOOTH_SCAN) != PackageManager.PERMISSION_GRANTED) {
                tvScanStatus.setText("Status: Missing Permission");
                return;
            }
        }

        scanner.startScan(filters, settings, scanCallback);
        isScanning = true;
        tvScanStatus.setText("Status: Scanning...");
        btnToggleScan.setText("Stop Scan");
    }

    private void stopScan() {
        // Check permissions before stopping scan
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
            if (ContextCompat.checkSelfPermission(this, Manifest.permission.BLUETOOTH_SCAN) != PackageManager.PERMISSION_GRANTED) {
                tvScanStatus.setText("Status: Missing Permission");
                return;
            }
        }

        if (scanner != null) {
            scanner.stopScan(scanCallback);
            Log.i(TAG, "Scan stopped.");
        }
        isScanning = false;
        tvScanStatus.setText("Status: Scan Stopped. Saving attendance...");
        btnToggleScan.setText("Start Scan");
        saveAttendanceToDb();
    }

    private final ScanCallback scanCallback = new ScanCallback() {
        @Override
        public void onScanResult(int callbackType, ScanResult result) {
            super.onScanResult(callbackType, result);
            byte[] serviceData = result.getScanRecord().getServiceData(SERVICE_UUID);

            if (serviceData != null) {
                try {
                    String payload = new String(serviceData, StandardCharsets.UTF_8);
                    String[] parts = payload.split(":");

                    if (parts.length == 2) {
                        String name = parts[0];
                        String id = parts[1];
                        int rssi = result.getRssi();
                        long time = System.currentTimeMillis();

                        ScannedStudent student = new ScannedStudent(name, id, rssi, time);
                        addOrUpdateStudent(student);
                    }
                } catch (Exception e) {
                    Log.e(TAG, "Error parsing service data", e);
                }
            }
        }

        @Override
        public void onScanFailed(int errorCode) {
            super.onScanFailed(errorCode);
            Log.e(TAG, "Scan failed with error code: " + errorCode);
            tvScanStatus.setText("Status: Scan Failed (" + errorCode + ")");
        }
    };

    private void addOrUpdateStudent(ScannedStudent student) {
        String studentKey = student.getId();

        if (scannedStudentMap.containsKey(studentKey)) {
            ScannedStudent existing = scannedStudentMap.get(studentKey);
            existing.setRssi(student.getRssi());
            existing.setLastSeen(student.getLastSeen());
        } else {
            scannedStudentMap.put(studentKey, student);
            scannedStudentList.add(student);
        }

        // Update UI on the main thread
        runOnUiThread(() -> studentAdapter.notifyDataSetChanged());
    }

    private void saveAttendanceToDb() {
        if (scannedStudentMap.isEmpty()) {
            tvScanStatus.setText("Status: Scan Stopped. No new records.");
            return;
        }

        int count = 0;
        for (ScannedStudent student : scannedStudentMap.values()) {
            dbHelper.addAttendanceRecord(
                    departmentId,
                    student.getName(),
                    student.getId(),
                    student.getLastSeen()
            );
            count++;
        }
        tvScanStatus.setText("Status: Scan Stopped. " + count + " records saved.");
    }

    private void showManualAddDialog() {
        AlertDialog.Builder builder = new AlertDialog.Builder(this);
        builder.setTitle("Add Student Manually");

        LinearLayout layout = new LinearLayout(this);
        layout.setOrientation(LinearLayout.VERTICAL);
        layout.setPadding(40, 20, 40, 20);

        final EditText etName = new EditText(this);
        etName.setHint("Student Name");
        layout.addView(etName);

        final EditText etId = new EditText(this);
        etId.setHint("Student ID");
        layout.addView(etId);

        builder.setView(layout);

        builder.setPositiveButton("Add", (dialog, which) -> {
            String name = etName.getText().toString().trim();
            String id = etId.getText().toString().trim();
            if (!name.isEmpty() && !id.isEmpty()) {
                ScannedStudent manualStudent = new ScannedStudent(name, id, 0, System.currentTimeMillis());
                addOrUpdateStudent(manualStudent);
            } else {
                Toast.makeText(this, "Name and ID cannot be empty", Toast.LENGTH_SHORT).show();
            }
        });
        builder.setNegativeButton("Cancel", (dialog, which) -> dialog.cancel());

        builder.show();
    }

    private void exportAttendanceToCSV() {
        Cursor cursor = dbHelper.getAttendanceForDepartment(departmentId);
        if (cursor == null || cursor.getCount() == 0) {
            Toast.makeText(this, "No attendance records to export.", Toast.LENGTH_SHORT).show();
            if (cursor != null) cursor.close();
            return;
        }

        StringBuilder csvContent = new StringBuilder();
        csvContent.append("Student Name,Student ID,Timestamp\n");

        SimpleDateFormat sdf = new SimpleDateFormat("yyyy-MM-dd HH:mm:ss", Locale.getDefault());

        try {
            while (cursor.moveToNext()) {
                String name = cursor.getString(cursor.getColumnIndexOrThrow(DatabaseHelper.COLUMN_ATTENDANCE_STUDENT_NAME));
                String id = cursor.getString(cursor.getColumnIndexOrThrow(DatabaseHelper.COLUMN_ATTENDANCE_STUDENT_ID));
                long timestamp = cursor.getLong(cursor.getColumnIndexOrThrow(DatabaseHelper.COLUMN_ATTENDANCE_TIMESTAMP));
                String formattedTime = sdf.format(new Date(timestamp));

                csvContent.append("\"").append(name).append("\",");
                csvContent.append("\"").append(id).append("\",");
                csvContent.append("\"").append(formattedTime).append("\"\n");
            }
        } finally {
            cursor.close();
        }

        saveFile(csvContent.toString());
    }

    private void saveFile(String csvContent) {
        String fileName = "attendance_" + departmentName.replaceAll("\\s+", "_") + "_" + System.currentTimeMillis() + ".csv";

        ContentValues values = new ContentValues();
        values.put(MediaStore.MediaColumns.DISPLAY_NAME, fileName);
        values.put(MediaStore.MediaColumns.MIME_TYPE, "text/csv");
        values.put(MediaStore.MediaColumns.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS + "/BluScan");

        Uri uri = getContentResolver().insert(MediaStore.Files.getContentUri("external"), values);

        if (uri != null) {
            try (OutputStream outputStream = getContentResolver().openOutputStream(uri)) {
                if (outputStream != null) {
                    outputStream.write(csvContent.getBytes());
                    Toast.makeText(this, "Exported to Downloads/BluScan", Toast.LENGTH_LONG).show();
                }
            } catch (IOException e) {
                Log.e(TAG, "Error writing to file", e);
                Toast.makeText(this, "Failed to export file.", Toast.LENGTH_SHORT).show();
            }
        } else {
            Toast.makeText(this, "Failed to create file in Downloads.", Toast.LENGTH_SHORT).show();
        }
    }

    @Override
    protected void onPause() {
        super.onPause();
        if (isScanning) {
            stopScan();
        }
    }
}