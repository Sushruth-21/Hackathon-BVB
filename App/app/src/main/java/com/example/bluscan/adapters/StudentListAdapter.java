package com.example.bluscan.adapters;

import android.content.Context;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.ArrayAdapter;
import android.widget.TextView;

import androidx.annotation.NonNull;
import androidx.annotation.Nullable;

import com.example.bluscan.R;
import com.example.bluscan.models.ScannedStudent;

import java.text.SimpleDateFormat;
import java.util.ArrayList;
import java.util.Date;
import java.util.Locale;

public class StudentListAdapter extends ArrayAdapter<ScannedStudent> {

    public StudentListAdapter(Context context, ArrayList<ScannedStudent> students) {
        super(context, 0, students);
    }

    @NonNull
    @Override
    public View getView(int position, @Nullable View convertView, @NonNull ViewGroup parent) {
        ScannedStudent student = getItem(position);

        if (convertView == null) {
            convertView = LayoutInflater.from(getContext()).inflate(R.layout.list_item_student, parent, false);
        }

        TextView tvNameId = convertView.findViewById(R.id.tvStudentNameId);
        TextView tvTimestamp = convertView.findViewById(R.id.tvStudentTimestamp);
        TextView tvRssi = convertView.findViewById(R.id.tvStudentRssi);

        if (student != null) {
            tvNameId.setText(student.getName() + " (" + student.getId() + ")");
            tvRssi.setText("RSSI: " + student.getRssi());

            SimpleDateFormat sdf = new SimpleDateFormat("HH:mm:ss", Locale.getDefault());
            String time = sdf.format(new Date(student.getLastSeen()));
            tvTimestamp.setText("Last Seen: " + time);
        }

        return convertView;
    }
}