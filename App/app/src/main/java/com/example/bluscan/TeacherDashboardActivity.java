package com.example.bluscan;

import android.content.Intent;
import android.os.Bundle;
import android.widget.ArrayAdapter;
import android.widget.Button;
import android.widget.EditText;
import android.widget.ListView;
import android.widget.Toast;

import com.example.bluscan.models.Department;

import java.util.ArrayList;

public class TeacherDashboardActivity extends BaseMenuActivity {

    private ListView lvDepartments;
    private EditText etDepartmentName;
    private Button btnAddDepartment;

    private ArrayList<Department> departmentList;
    private ArrayAdapter<Department> departmentAdapter;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_teacher_dashboard);

        lvDepartments = findViewById(R.id.lvDepartments);
        etDepartmentName = findViewById(R.id.etDepartmentName);
        btnAddDepartment = findViewById(R.id.btnAddDepartment);

        departmentList = new ArrayList<>();
        departmentAdapter = new ArrayAdapter<>(this, android.R.layout.simple_list_item_1, departmentList);
        lvDepartments.setAdapter(departmentAdapter);

        btnAddDepartment.setOnClickListener(v -> addDepartment());

        lvDepartments.setOnItemClickListener((parent, view, position, id) -> {
            Department selectedDept = departmentList.get(position);
            Intent intent = new Intent(TeacherDashboardActivity.this, ScannerActivity.class);
            intent.putExtra("DEPARTMENT_ID", selectedDept.getId());
            intent.putExtra("DEPARTMENT_NAME", selectedDept.getName());
            startActivity(intent);
        });
    }

    @Override
    protected void onResume() {
        super.onResume();
        loadDepartments();
    }

    private void loadDepartments() {
        departmentList.clear();
        departmentList.addAll(dbHelper.getDepartments(authManager.getUserId()));
        departmentAdapter.notifyDataSetChanged();
    }

    private void addDepartment() {
        String deptName = etDepartmentName.getText().toString().trim();
        if (deptName.isEmpty()) {
            Toast.makeText(this, "Please enter a department name", Toast.LENGTH_SHORT).show();
            return;
        }

        long id = dbHelper.addDepartment(deptName, authManager.getUserId());
        if (id != -1) {
            Toast.makeText(this, "Department added", Toast.LENGTH_SHORT).show();
            etDepartmentName.setText("");
            loadDepartments();
        } else {
            Toast.makeText(this, "Failed to add department", Toast.LENGTH_SHORT).show();
        }
    }
}