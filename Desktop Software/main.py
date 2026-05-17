
import customtkinter as ctk
from tkinter import ttk, messagebox
import threading
import database
import bluetooth_handler
import mongodb_handler
from datetime import datetime

class BluetoothAttendanceApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Bluetooth Attendance Tracker")
        self.geometry("1100x700")

        ctk.set_appearance_mode("System")  # Default to system theme
        ctk.set_default_color_theme("blue")

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.registered_devices = database.load_registered_devices()
        self.attendance_history = database.load_attendance_history()  # Past sessions
        self.current_session = []  # Current attendance session
        self.session_place = ""  # Current session place
        self.session_admin = ""  # Current session admin
        self.session_start_time = None
        self.stop_scan_event = threading.Event()
        self.scan_thread = None
        self.is_scanning = False
        self.cutoff_time = None  # Time after which marks will be "Late"
        self.scanned_tokens = set()  # Track scanned tokens in current session

        self.create_sidebar()
        self.create_main_view()

        self.populate_history_tree()

    def create_sidebar(self):
        sidebar_frame = ctk.CTkFrame(self, width=200, corner_radius=0)
        sidebar_frame.grid(row=0, column=0, rowspan=4, sticky="nsw")
        sidebar_frame.grid_rowconfigure(4, weight=1)

        logo_label = ctk.CTkLabel(sidebar_frame, text="BLE Tracker", font=ctk.CTkFont(size=20, weight="bold"))
        logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        self.home_button = ctk.CTkButton(sidebar_frame, text="Home", command=self.home_frame)
        self.home_button.grid(row=1, column=0, padx=20, pady=10)

        self.history_button = ctk.CTkButton(sidebar_frame, text="History", command=self.history_frame)
        self.history_button.grid(row=2, column=0, padx=20, pady=10)

        self.admin_button = ctk.CTkButton(sidebar_frame, text="Admin", command=self.admin_frame)
        self.admin_button.grid(row=3, column=0, padx=20, pady=10)

        appearance_mode_label = ctk.CTkLabel(sidebar_frame, text="Appearance Mode:", anchor="w")
        appearance_mode_label.grid(row=5, column=0, padx=20, pady=(10, 0))
        self.appearance_mode_menu = ctk.CTkOptionMenu(sidebar_frame, values=["Light", "Dark", "System"],
                                                     command=self.change_appearance_mode)
        self.appearance_mode_menu.grid(row=6, column=0, padx=20, pady=(10, 20))

    def create_main_view(self):
        self.main_frame = ctk.CTkFrame(self, corner_radius=0)
        self.main_frame.grid(row=0, column=1, sticky="nsew")

        self.notebook = ttk.Notebook(self.main_frame)
        self.notebook.pack(expand=True, fill="both", padx=10, pady=10)

        self.home_tab = ctk.CTkFrame(self.notebook)
        self.history_tab = ctk.CTkFrame(self.notebook)
        self.admin_tab = ctk.CTkFrame(self.notebook)

        self.notebook.add(self.home_tab, text="Home")
        self.notebook.add(self.history_tab, text="History")
        self.notebook.add(self.admin_tab, text="Admin")

        self.create_home_tab()
        self.create_history_tab()
        self.create_admin_tab()

    def create_home_tab(self):
        # Create scrollable frame for home tab
        home_scrollable = ctk.CTkScrollableFrame(self.home_tab)
        home_scrollable.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Registration Form
        reg_frame = ctk.CTkFrame(home_scrollable)
        reg_frame.pack(pady=10, padx=10, fill="x")

        ctk.CTkLabel(reg_frame, text="Device Registration", font=ctk.CTkFont(size=16, weight="bold")).grid(row=0, column=0, columnspan=2, pady=10)

        ctk.CTkLabel(reg_frame, text="Name:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.name_entry = ctk.CTkEntry(reg_frame, placeholder_text="Student Name")
        self.name_entry.grid(row=1, column=1, padx=10, pady=5, sticky="ew")

        ctk.CTkLabel(reg_frame, text="USN:").grid(row=2, column=0, padx=10, pady=5, sticky="w")
        self.usn_entry = ctk.CTkEntry(reg_frame, placeholder_text="e.g., 2jh23AI001")
        self.usn_entry.grid(row=2, column=1, padx=10, pady=5, sticky="ew")

        self.register_button = ctk.CTkButton(reg_frame, text="Register Device", command=self.register_device)
        self.register_button.grid(row=3, column=0, columnspan=2, pady=10)

        # Delete Profile Section
        delete_frame = ctk.CTkFrame(home_scrollable)
        delete_frame.pack(pady=10, padx=10, fill="x")

        ctk.CTkLabel(delete_frame, text="Delete Profile", font=ctk.CTkFont(size=16, weight="bold")).grid(row=0, column=0, columnspan=2, pady=10)

        ctk.CTkLabel(delete_frame, text="USN/Token:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.delete_usn_entry = ctk.CTkEntry(delete_frame, placeholder_text="Enter USN or 7-digit token")
        self.delete_usn_entry.grid(row=1, column=1, padx=10, pady=5, sticky="ew")

        self.delete_button = ctk.CTkButton(delete_frame, text="Delete Profile", command=self.delete_profile, fg_color="red", hover_color="darkred")
        self.delete_button.grid(row=2, column=0, columnspan=2, pady=10)

        # Manual Attendance
        manual_frame = ctk.CTkFrame(home_scrollable)
        manual_frame.pack(pady=10, padx=10, fill="x")

        ctk.CTkLabel(manual_frame, text="Manual Attendance", font=ctk.CTkFont(size=16, weight="bold")).grid(row=0, column=0, columnspan=2, pady=10)

        ctk.CTkLabel(manual_frame, text="USN/Token:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.manual_usn_entry = ctk.CTkEntry(manual_frame, placeholder_text="Enter USN or 7-digit token")
        self.manual_usn_entry.grid(row=1, column=1, padx=10, pady=5, sticky="ew")

        self.manual_mark_button = ctk.CTkButton(manual_frame, text="Mark Manually", command=self.mark_manually)
        self.manual_mark_button.grid(row=2, column=0, columnspan=2, pady=10)

        # Attendance Scanning
        scan_frame = ctk.CTkFrame(home_scrollable)
        scan_frame.pack(pady=10, padx=10, fill="both", expand=True)

        ctk.CTkLabel(scan_frame, text="Attendance", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)

        # Time and Place settings frame
        settings_frame = ctk.CTkFrame(scan_frame)
        settings_frame.pack(pady=5, padx=10, fill="x")
        
        ctk.CTkLabel(settings_frame, text="Place:").pack(side="left", padx=5)
        self.session_place_entry = ctk.CTkEntry(settings_frame, placeholder_text="e.g., Lab 1, Room 204", width=150)
        self.session_place_entry.pack(side="left", padx=5)
        
        ctk.CTkLabel(settings_frame, text="Cutoff Time (HH:MM):").pack(side="left", padx=(20, 5))
        self.cutoff_time_entry = ctk.CTkEntry(settings_frame, placeholder_text="e.g., 09:30", width=100)
        self.cutoff_time_entry.pack(side="left", padx=5)
        
        self.set_cutoff_button = ctk.CTkButton(settings_frame, text="Set Cutoff", command=self.set_cutoff_time, width=100)
        self.set_cutoff_button.pack(side="left", padx=5)
        
        self.cutoff_status_label = ctk.CTkLabel(settings_frame, text="No cutoff time set", text_color="gray")
        self.cutoff_status_label.pack(side="left", padx=10)

        # Button frame
        button_frame = ctk.CTkFrame(scan_frame)
        button_frame.pack(pady=5, padx=10, fill="x")

        self.scan_button = ctk.CTkButton(button_frame, text="Start Scanning", command=self.start_scan_thread)
        self.scan_button.pack(side="left", padx=10, pady=10)

        self.stop_scan_button = ctk.CTkButton(button_frame, text="Stop Scanning", command=self.stop_scan, state="disabled")
        self.stop_scan_button.pack(side="left", padx=10, pady=10)
        
        self.finalize_button = ctk.CTkButton(button_frame, text="Finalize Attendance", command=self.finalize_attendance, fg_color="orange", hover_color="darkorange")
        self.finalize_button.pack(side="left", padx=10, pady=10)
        
        self.clear_button = ctk.CTkButton(button_frame, text="Clear & Save Session", command=self.clear_and_save_session, fg_color="purple", hover_color="darkviolet")
        self.clear_button.pack(side="left", padx=10, pady=10)

        self.progress_bar = ctk.CTkProgressBar(scan_frame)
        self.progress_bar.pack(pady=10, fill="x", padx=20)
        self.progress_bar.set(0)

        self.attendance_tree = ttk.Treeview(scan_frame, columns=("Name", "USN", "Device Name", "Device ID", "Token", "Timestamp", "Status"), show="headings")
        self.attendance_tree.heading("Name", text="Name")
        self.attendance_tree.heading("USN", text="USN")
        self.attendance_tree.heading("Device Name", text="Device Name")
        self.attendance_tree.heading("Device ID", text="Device ID")
        self.attendance_tree.heading("Token", text="Token")
        self.attendance_tree.heading("Timestamp", text="Timestamp")
        self.attendance_tree.heading("Status", text="Status")
        self.attendance_tree.pack(pady=10, padx=10, fill="both", expand=True)
        
        # Add scrollbar for attendance tree
        attendance_scrollbar = ttk.Scrollbar(scan_frame, orient="vertical", command=self.attendance_tree.yview)
        attendance_scrollbar.pack(side="right", fill="y")
        self.attendance_tree.configure(yscrollcommand=attendance_scrollbar.set)

    def create_history_tab(self):
        # Filters frame
        filters_frame = ctk.CTkFrame(self.history_tab)
        filters_frame.pack(pady=10, padx=10, fill="x")
        
        ctk.CTkLabel(filters_frame, text="Filters:", font=ctk.CTkFont(size=14, weight="bold")).pack(side="left", padx=10)
        
        ctk.CTkLabel(filters_frame, text="Date:").pack(side="left", padx=(20, 5))
        self.filter_date_entry = ctk.CTkEntry(filters_frame, placeholder_text="YYYY-MM-DD", width=120)
        self.filter_date_entry.pack(side="left", padx=5)
        
        ctk.CTkLabel(filters_frame, text="Place:").pack(side="left", padx=(20, 5))
        self.filter_place_entry = ctk.CTkEntry(filters_frame, placeholder_text="e.g., Lab 1", width=120)
        self.filter_place_entry.pack(side="left", padx=5)
        
        ctk.CTkLabel(filters_frame, text="Status:").pack(side="left", padx=(20, 5))
        self.filter_status_combo = ctk.CTkOptionMenu(filters_frame, values=["All", "Present", "Late", "Absent"], width=100)
        self.filter_status_combo.set("All")
        self.filter_status_combo.pack(side="left", padx=5)
        
        self.apply_filter_button = ctk.CTkButton(filters_frame, text="Apply Filters", command=self.populate_history_tree, width=100)
        self.apply_filter_button.pack(side="left", padx=10)
        
        self.clear_filter_button = ctk.CTkButton(filters_frame, text="Clear Filters", command=self.clear_filters, width=100)
        self.clear_filter_button.pack(side="left", padx=5)
        
        # Control buttons frame
        history_controls_frame = ctk.CTkFrame(self.history_tab)
        history_controls_frame.pack(pady=10, padx=10, fill="x")

        self.refresh_history_button = ctk.CTkButton(history_controls_frame, text="Refresh History", command=self.populate_history_tree)
        self.refresh_history_button.pack(side="left", padx=10)

        self.export_csv_button = ctk.CTkButton(history_controls_frame, text="Export to CSV", command=self.export_to_csv)
        self.export_csv_button.pack(side="left", padx=10)

        self.export_json_button = ctk.CTkButton(history_controls_frame, text="Export to JSON", command=self.export_to_json)
        self.export_json_button.pack(side="left", padx=10)
        
        # MongoDB upload button
        self.upload_mongodb_button = ctk.CTkButton(history_controls_frame, text="Upload to MongoDB", 
                                                   command=self.upload_to_mongodb, 
                                                   fg_color="#00A67E", hover_color="#008C6A")
        self.upload_mongodb_button.pack(side="left", padx=10)

        # History tree with session grouping
        self.history_tree = ttk.Treeview(self.history_tab, 
                                        columns=("Date", "Time", "Place", "Name", "USN", "Token", "Status", "Timestamp"), 
                                        show="headings")
        self.history_tree.heading("Date", text="Session Date")
        self.history_tree.heading("Time", text="Session Time")
        self.history_tree.heading("Place", text="Place")
        self.history_tree.heading("Name", text="Name")
        self.history_tree.heading("USN", text="USN")
        self.history_tree.heading("Token", text="Token")
        self.history_tree.heading("Status", text="Status")
        self.history_tree.heading("Timestamp", text="Mark Time")
        
        # Set column widths
        self.history_tree.column("Date", width=100)
        self.history_tree.column("Time", width=80)
        self.history_tree.column("Place", width=100)
        self.history_tree.column("Name", width=120)
        self.history_tree.column("USN", width=100)
        self.history_tree.column("Token", width=80)
        self.history_tree.column("Status", width=80)
        self.history_tree.column("Timestamp", width=150)
        
        self.history_tree.pack(pady=10, padx=10, fill="both", expand=True)
        
        # Add scrollbar for history tree
        history_scrollbar = ttk.Scrollbar(self.history_tab, orient="vertical", command=self.history_tree.yview)
        history_scrollbar.pack(side="right", fill="y")
        self.history_tree.configure(yscrollcommand=history_scrollbar.set)

    def create_admin_tab(self):
        # Create scrollable frame for admin tab
        admin_scrollable = ctk.CTkScrollableFrame(self.admin_tab)
        admin_scrollable.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Admin Selection
        admin_frame = ctk.CTkFrame(admin_scrollable)
        admin_frame.pack(pady=20, padx=20, fill="x")

        ctk.CTkLabel(admin_frame, text="Admin Controls", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)

        ctk.CTkLabel(admin_frame, text="Select Admin/Instructor:").pack(pady=5)
        self.admin_name_entry = ctk.CTkEntry(admin_frame, placeholder_text="Enter admin name")
        self.admin_name_entry.pack(pady=5, padx=20, fill="x")
        
        self.set_admin_button = ctk.CTkButton(admin_frame, text="Set as Current Admin", command=self.set_admin)
        self.set_admin_button.pack(pady=10)
        
        self.current_admin_label = ctk.CTkLabel(admin_frame, text="Current Admin: None", font=ctk.CTkFont(size=12, weight="bold"), text_color="gray")
        self.current_admin_label.pack(pady=10)

        # Admin Timetable/Schedule View
        schedule_frame = ctk.CTkFrame(admin_scrollable)
        schedule_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        ctk.CTkLabel(schedule_frame, text="Admin Schedule / Timetable", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)
        
        # Filter controls for timetable
        filter_frame = ctk.CTkFrame(schedule_frame)
        filter_frame.pack(pady=10, fill="x")
        
        ctk.CTkLabel(filter_frame, text="Filter by Admin:").pack(side="left", padx=10)
        self.admin_filter_entry = ctk.CTkEntry(filter_frame, placeholder_text="Admin name", width=150)
        self.admin_filter_entry.pack(side="left", padx=5)
        
        ctk.CTkLabel(filter_frame, text="Date:").pack(side="left", padx=(20, 5))
        self.admin_date_filter = ctk.CTkEntry(filter_frame, placeholder_text="YYYY-MM-DD", width=120)
        self.admin_date_filter.pack(side="left", padx=5)
        
        self.apply_admin_filter = ctk.CTkButton(filter_frame, text="Apply Filter", command=self.populate_admin_schedule, width=100)
        self.apply_admin_filter.pack(side="left", padx=10)
        
        self.clear_admin_filter = ctk.CTkButton(filter_frame, text="Clear", command=self.clear_admin_filters, width=80)
        self.clear_admin_filter.pack(side="left", padx=5)
        
        # Timetable tree
        self.admin_schedule_tree = ttk.Treeview(schedule_frame, 
                                                columns=("Admin", "Date", "Time", "Place", "Students", "Present", "Late", "Absent"), 
                                                show="headings")
        self.admin_schedule_tree.heading("Admin", text="Admin/Instructor")
        self.admin_schedule_tree.heading("Date", text="Date")
        self.admin_schedule_tree.heading("Time", text="Time")
        self.admin_schedule_tree.heading("Place", text="Place")
        self.admin_schedule_tree.heading("Students", text="Total Students")
        self.admin_schedule_tree.heading("Present", text="Present")
        self.admin_schedule_tree.heading("Late", text="Late")
        self.admin_schedule_tree.heading("Absent", text="Absent")
        
        # Set column widths
        self.admin_schedule_tree.column("Admin", width=120)
        self.admin_schedule_tree.column("Date", width=100)
        self.admin_schedule_tree.column("Time", width=80)
        self.admin_schedule_tree.column("Place", width=120)
        self.admin_schedule_tree.column("Students", width=80)
        self.admin_schedule_tree.column("Present", width=80)
        self.admin_schedule_tree.column("Late", width=80)
        self.admin_schedule_tree.column("Absent", width=80)
        
        self.admin_schedule_tree.pack(pady=10, padx=10, fill="both", expand=True)
        
        # Add scrollbar
        admin_scrollbar = ttk.Scrollbar(schedule_frame, orient="vertical", command=self.admin_schedule_tree.yview)
        admin_scrollbar.pack(side="right", fill="y")
        self.admin_schedule_tree.configure(yscrollcommand=admin_scrollbar.set)
        
        # MongoDB Status Section
        mongodb_frame = ctk.CTkFrame(admin_scrollable)
        mongodb_frame.pack(pady=20, padx=20, fill="x")
        
        ctk.CTkLabel(mongodb_frame, text="Cloud Database (MongoDB)", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)
        
        # Stats display
        self.mongodb_stats_label = ctk.CTkLabel(mongodb_frame, text="Loading...", font=ctk.CTkFont(size=12))
        self.mongodb_stats_label.pack(pady=10)
        
        # Refresh button
        self.refresh_mongodb_button = ctk.CTkButton(mongodb_frame, text="Refresh MongoDB Stats", 
                                                    command=self.refresh_mongodb_stats, width=150)
        self.refresh_mongodb_button.pack(pady=5)
        
        # Load initial stats
        self.refresh_mongodb_stats()


    def home_frame(self):
        self.notebook.select(self.home_tab)

    def history_frame(self):
        self.notebook.select(self.history_tab)

    def admin_frame(self):
        self.notebook.select(self.admin_tab)

    def change_appearance_mode(self, new_appearance_mode: str):
        ctk.set_appearance_mode(new_appearance_mode)

    def mark_manually(self):
        usn_or_token = self.manual_usn_entry.get()
        if not usn_or_token:
            messagebox.showerror("Error", "Please enter a USN or token.")
            return

        token = usn_or_token[-7:]

        if token not in self.registered_devices:
            messagebox.showerror("Error", f"No device registered with token {token}.")
            return

        device = self.registered_devices[token]
        current_time = datetime.now()
        
        # Determine status based on cutoff time
        status = "Present (Manual)"
        tag = 'present'
        if self.cutoff_time and current_time > self.cutoff_time:
            status = "Late (Manual)"
            tag = 'late'
        
        # Check if already marked in current session
        already_marked = any(
            record["usn"] == device["usn"]
            for record in self.current_session
        )
        
        if not already_marked:
            timestamp = datetime.now().isoformat()
            attendance_record = {
                "name": device["name"],
                "usn": device["usn"],
                "token": token,
                "timestamp": timestamp,
                "status": status
            }
            self.current_session.append(attendance_record)
            
            self.scanned_tokens.add(token)
            
            self.attendance_tree.insert("", "end", values=(
                device["name"], device["usn"], device.get("device_name", "N/A"), 
                device.get("device_id", "N/A"), token, timestamp, status
            ), tags=(tag,))
            
            # Configure tag colors
            self.attendance_tree.tag_configure('present', background='#ccffcc')
            self.attendance_tree.tag_configure('late', background='#ffffcc')
            
            messagebox.showinfo("Success", f"Attendance marked for {device['name']} as {status}.")
            self.manual_usn_entry.delete(0, 'end')
        else:
            messagebox.showinfo("Info", f"{device['name']} has already been marked in this session.")


    def delete_profile(self):
        usn_or_token = self.delete_usn_entry.get().strip()
        if not usn_or_token:
            messagebox.showerror("Error", "Please enter a USN or token.")
            return

        token = usn_or_token[-7:]

        if token not in self.registered_devices:
            messagebox.showerror("Error", f"No device registered with token {token}.")
            return

        device = self.registered_devices[token]
        response = messagebox.askyesno("Confirm Delete", 
                                       f"Are you sure you want to delete the profile for:\n\n"
                                       f"Name: {device['name']}\n"
                                       f"USN: {device['usn']}\n"
                                       f"Token: {token}")
        
        if response:
            if database.delete_device(self.registered_devices, token):
                messagebox.showinfo("Success", f"Profile for {device['name']} deleted successfully.")
                self.delete_usn_entry.delete(0, 'end')
            else:
                messagebox.showerror("Error", "Failed to delete profile.")

    def set_admin(self):
        """Set the current admin for the session"""
        admin_name = self.admin_name_entry.get().strip()
        if not admin_name:
            messagebox.showerror("Error", "Please enter an admin name.")
            return
        
        self.session_admin = admin_name
        self.current_admin_label.configure(text=f"Current Admin: {admin_name}", text_color="green")
        messagebox.showinfo("Success", f"Admin set to: {admin_name}")
    
    def clear_admin_filters(self):
        """Clear admin filter fields"""
        self.admin_filter_entry.delete(0, 'end')
        self.admin_date_filter.delete(0, 'end')
        self.populate_admin_schedule()
    
    def populate_admin_schedule(self):
        """Populate admin schedule/timetable from history"""
        for item in self.admin_schedule_tree.get_children():
            self.admin_schedule_tree.delete(item)
        
        # Get filter values
        filter_admin = self.admin_filter_entry.get().strip().lower()
        filter_date = self.admin_date_filter.get().strip()
        
        # Reload history
        self.attendance_history = database.load_attendance_history()
        
        for session in self.attendance_history:
            session_date = session.get("date", "N/A")
            session_time = session.get("time", "N/A")
            place = session.get("place", "N/A")
            admin = session.get("admin", "Unknown")
            
            # Apply filters
            if filter_admin and filter_admin not in admin.lower():
                continue
            
            if filter_date and session_date != filter_date:
                continue
            
            # Calculate statistics
            records = session.get("records", [])
            total_students = len(records)
            present_count = sum(1 for r in records if r.get("status") == "Present")
            late_count = sum(1 for r in records if r.get("status") == "Late")
            absent_count = sum(1 for r in records if r.get("status") == "Absent")
            
            self.admin_schedule_tree.insert("", "end", values=(
                admin,
                session_date,
                session_time,
                place,
                total_students,
                present_count,
                late_count,
                absent_count
            ))

    def refresh_mongodb_stats(self):
        """Refresh MongoDB statistics display"""
        def fetch_stats():
            stats, error = mongodb_handler.get_mongodb_stats()
            self.after(0, lambda: self.update_mongodb_stats(stats, error))
        
        thread = threading.Thread(target=fetch_stats, daemon=True)
        thread.start()
    
    def update_mongodb_stats(self, stats, error):
        """Update MongoDB stats label"""
        if error:
            self.mongodb_stats_label.configure(
                text=f"⚠️ Connection Error\n{error}",
                text_color="red"
            )
        elif stats:
            self.mongodb_stats_label.configure(
                text=f"✓ Connected to MongoDB Atlas\n"
                     f"Sessions in Cloud: {stats['total_sessions']}\n"
                     f"Students in Cloud: {stats['total_students']}\n"
                     f"Latest Upload: {stats['latest_upload'][:19] if stats['latest_upload'] != 'Never' else 'Never'}",
                text_color="green"
            )
        else:
            self.mongodb_stats_label.configure(
                text="No stats available",
                text_color="gray"
            )

    def set_cutoff_time(self):
        cutoff_str = self.cutoff_time_entry.get().strip()
        if not cutoff_str:
            messagebox.showerror("Error", "Please enter a cutoff time (HH:MM)")
            return
        
        try:
            time_parts = cutoff_str.split(":")
            if len(time_parts) != 2:
                raise ValueError("Invalid format")
            
            hours = int(time_parts[0])
            minutes = int(time_parts[1])
            
            if hours < 0 or hours > 23 or minutes < 0 or minutes > 59:
                raise ValueError("Invalid time")
            
            today = datetime.now().date()
            self.cutoff_time = datetime.combine(today, datetime.strptime(cutoff_str, "%H:%M").time())
            self.cutoff_status_label.configure(text=f"Cutoff: {cutoff_str}", text_color="green")
            messagebox.showinfo("Success", f"Cutoff time set to {cutoff_str}.\nStudents scanned after this will be marked 'Late'.")
        except ValueError:
            messagebox.showerror("Error", "Invalid time format. Use HH:MM (e.g., 09:30)")

    def finalize_attendance(self):
        """Mark all non-scanned registered students as Absent"""
        if not self.registered_devices:
            messagebox.showinfo("Info", "No registered devices to finalize.")
            return
        
        response = messagebox.askyesno("Finalize Attendance", 
                                      "This will mark all non-scanned students as ABSENT.\n\n"
                                      "Are you sure you want to finalize attendance?")
        if not response:
            return
        
        absent_count = 0
        
        for token, device in self.registered_devices.items():
            if token not in self.scanned_tokens:
                # Check if already marked in current session
                already_marked = any(
                    record["usn"] == device["usn"]
                    for record in self.current_session
                )
                
                if not already_marked:
                    timestamp = datetime.now().isoformat()
                    attendance_record = {
                        "name": device["name"],
                        "usn": device["usn"],
                        "token": token,
                        "timestamp": timestamp,
                        "status": "Absent"
                    }
                    self.current_session.append(attendance_record)
                    
                    # Update GUI
                    self.attendance_tree.insert("", "end", values=(
                        device["name"], device["usn"], device.get("device_name", "N/A"), 
                        device.get("device_id", "N/A"), token, timestamp, "Absent"
                    ), tags=('absent',))
                    absent_count += 1
        
        # Configure tag colors
        self.attendance_tree.tag_configure('absent', background='#ffcccc')
        
        messagebox.showinfo("Finalized", f"Attendance finalized.\n{absent_count} students marked as Absent.")

    def clear_and_save_session(self):
        """Clear current attendance and save to history"""
        if not self.current_session:
            messagebox.showinfo("Info", "No attendance records to save.")
            return
        
        # Get session place
        place = self.session_place_entry.get().strip()
        if not place:
            response = messagebox.askyesno("No Place Set", 
                                          "No place/location was specified for this session.\n\n"
                                          "Do you want to continue without a place?")
            if not response:
                return
            place = "Unspecified"
        
        # Get admin (use current admin or ask)
        admin = self.session_admin if self.session_admin else "Unknown"
        
        # Create session data
        session_data = {
            "date": datetime.now().strftime("%Y-%m-%d"),
            "time": datetime.now().strftime("%H:%M:%S"),
            "place": place,
            "admin": admin,
            "session_start": self.session_start_time.isoformat() if self.session_start_time else datetime.now().isoformat(),
            "records": self.current_session
        }
        
        # Save to history
        database.save_current_session(session_data)
        
        # Clear current session
        record_count = len(self.current_session)
        self.current_session = []
        self.scanned_tokens.clear()
        self.cutoff_time = None
        self.session_start_time = None
        self.session_admin = ""
        
        # Clear GUI
        for item in self.attendance_tree.get_children():
            self.attendance_tree.delete(item)
        
        # Reset UI
        self.cutoff_time_entry.delete(0, 'end')
        self.session_place_entry.delete(0, 'end')
        self.cutoff_status_label.configure(text="No cutoff time set", text_color="gray")
        self.current_admin_label.configure(text="Current Admin: None", text_color="gray")
        
        # Refresh history and admin schedule
        self.populate_history_tree()
        self.populate_admin_schedule()
        
        messagebox.showinfo("Session Saved", 
                          f"Attendance session saved to history!\n\n"
                          f"Admin: {admin}\n"
                          f"Place: {place}\n"
                          f"Records: {record_count}\n\n"
                          f"Current attendance cleared.")


    def register_device(self):
        name = self.name_entry.get()
        usn = self.usn_entry.get()

        if not all([name, usn]):
            messagebox.showerror("Error", "Name and USN are required for registration.")
            return

        if len(usn) < 7:
            messagebox.showerror("Error", "USN must be at least 7 characters long.")
            return

        token = usn[-7:]
        if token in self.registered_devices:
            existing_device = self.registered_devices[token]
            messagebox.showerror("Error", 
                               f"A device with this USN is already registered:\n\n"
                               f"Name: {existing_device['name']}\n"
                               f"USN: {existing_device['usn']}\n\n"
                               f"Please delete the existing profile first or use a different USN.")
            return

        try:
            token, new_device = database.register_device(self.registered_devices, name, usn)
            self.registered_devices[token] = new_device
            messagebox.showinfo("Success", f"Device registered for {name} with token {token}")
            self.name_entry.delete(0, 'end')
            self.usn_entry.delete(0, 'end')
        except ValueError as e:
            messagebox.showerror("Error", str(e))


    def start_scan_thread(self):
        if self.is_scanning:
            messagebox.showwarning("Warning", "Scan is already in progress.")
            return
        
        # Set session start time if not already set
        if not self.session_start_time:
            self.session_start_time = datetime.now()
            
        self.is_scanning = True
        self.scan_button.configure(state="disabled")
        self.stop_scan_button.configure(state="normal")
        self.progress_bar.start()
        self.stop_scan_event.clear()
        self.scan_thread = threading.Thread(target=self.scan_for_devices, daemon=True)
        self.scan_thread.start()

    def stop_scan(self):
        if not self.is_scanning:
            return
        self.stop_scan_event.set()
        self.stop_scan_button.configure(state="disabled")
        self.progress_bar.stop()
        self.progress_bar.set(0)
        messagebox.showinfo("Scan Stopped", "Scanning has been stopped.")


    def scan_for_devices(self):
        """
        Scans for BLE devices using the bluetooth_handler.
        """
        print("Scanning for devices...")
        found_tokens = bluetooth_handler.run_ble_scan(self.registered_devices, self.stop_scan_event, scan_duration=10)
        self.after(0, self.update_attendance, found_tokens)


    def update_attendance(self, found_tokens):
        new_attendees = 0
        late_attendees = 0
        current_time = datetime.now()

        for token in found_tokens:
            if token in self.registered_devices:
                device = self.registered_devices[token]
                
                # Determine status based on cutoff time
                status = "Present"
                tag = 'present'
                if self.cutoff_time and current_time > self.cutoff_time:
                    status = "Late"
                    tag = 'late'
                    late_attendees += 1
                else:
                    new_attendees += 1
                
                # Check if already marked in current session
                already_marked = any(
                    record["usn"] == device["usn"]
                    for record in self.current_session
                )
                
                if not already_marked:
                    timestamp = datetime.now().isoformat()
                    attendance_record = {
                        "name": device["name"],
                        "usn": device["usn"],
                        "token": token,
                        "timestamp": timestamp,
                        "status": status
                    }
                    self.current_session.append(attendance_record)
                    
                    # Track scanned tokens
                    self.scanned_tokens.add(token)
                    
                    # Update GUI with token displayed
                    self.attendance_tree.insert("", "end", values=(
                        device["name"], device["usn"], device.get("device_name", "N/A"), 
                        device.get("device_id", "N/A"), token, timestamp, status
                    ), tags=(tag,))

        # Configure tag colors
        self.attendance_tree.tag_configure('present', background='#ccffcc')
        self.attendance_tree.tag_configure('late', background='#ffffcc')
        
        self.is_scanning = False
        self.progress_bar.stop()
        self.progress_bar.set(0)
        self.scan_button.configure(state="normal")
        self.stop_scan_button.configure(state="disabled")
        
        if not self.stop_scan_event.is_set():
            msg = f"Scan finished.\n\nPresent: {new_attendees}"
            if late_attendees > 0:
                msg += f"\nLate: {late_attendees}"
            msg += f"\nTotal scanned: {len(found_tokens)}"
            messagebox.showinfo("Scan Complete", msg)


    def clear_filters(self):
        """Clear all filter fields"""
        self.filter_date_entry.delete(0, 'end')
        self.filter_place_entry.delete(0, 'end')
        self.filter_status_combo.set("All")
        self.populate_history_tree()

    def populate_history_tree(self):
        """Populate history tree with session-based data and apply filters"""
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
        
        # Get filter values
        filter_date = self.filter_date_entry.get().strip()
        filter_place = self.filter_place_entry.get().strip().lower()
        filter_status = self.filter_status_combo.get()
        
        # Reload history from disk to ensure fresh data
        self.attendance_history = database.load_attendance_history()
        
        total_records = 0
        displayed_records = 0
        
        for session in self.attendance_history:
            session_date = session.get("date", "N/A")
            session_time = session.get("time", "N/A")
            place = session.get("place", "N/A")
            
            # Apply date filter
            if filter_date and session_date != filter_date:
                continue
            
            # Apply place filter
            if filter_place and filter_place not in place.lower():
                continue
            
            for record in session.get("records", []):
                total_records += 1
                status = record.get("status", "")
                
                # Apply status filter
                if filter_status != "All" and status != filter_status:
                    continue
                
                displayed_records += 1
                self.history_tree.insert("", "end", values=(
                    session_date,
                    session_time,
                    place,
                    record.get("name", ""),
                    record.get("usn", ""),
                    record.get("token", ""),
                    status,
                    record.get("timestamp", "")
                ))
        
        # Update window title or status to show filter results
        if filter_date or filter_place or filter_status != "All":
            print(f"Filter applied: Showing {displayed_records} of {total_records} records")




    def export_to_csv(self):
        filename = database.export_to_csv(self.attendance_history)
        if filename:
            messagebox.showinfo("Success", f"Attendance history exported to:\n{filename}")
        else:
            messagebox.showinfo("Info", "No history to export.")

    def export_to_json(self):
        filename = database.export_to_json(self.attendance_history)
        if filename:
            messagebox.showinfo("Success", f"Attendance history exported to:\n{filename}")
        else:
            messagebox.showinfo("Info", "No history to export.")
    
    def upload_to_mongodb(self):
        """Upload all attendance history and registered students to MongoDB"""
        if not self.attendance_history:
            messagebox.showinfo("Info", "No attendance history to upload.")
            return
        
        # Show confirmation dialog with student count
        student_count = len(self.registered_devices)
        session_count = len(self.attendance_history)
        
        # Get current place (if set)
        current_place = self.session_place_entry.get().strip() or "Not specified"
        
        response = messagebox.askyesno("Upload to MongoDB", 
                                      f"This will upload:\n"
                                      f"• {session_count} session(s)\n"
                                      f"• {student_count} registered student(s)\n"
                                      f"• Current place: {current_place}\n\n"
                                      "Do you want to continue?")
        if not response:
            return
        
        # Show progress message
        self.upload_mongodb_button.configure(state="disabled", text="Uploading...")
        self.update()
        
        # Upload in a thread to prevent UI freezing
        def upload_thread():
            success, message = mongodb_handler.upload_sessions_to_mongodb(
                self.attendance_history, 
                self.registered_devices,
                current_place
            )
            
            # Update UI in main thread
            self.after(0, lambda: self.upload_complete(success, message))
        
        thread = threading.Thread(target=upload_thread, daemon=True)
        thread.start()
    
    def upload_complete(self, success, message):
        """Called when MongoDB upload completes"""
        self.upload_mongodb_button.configure(state="normal", text="Upload to MongoDB")
        
        if success:
            messagebox.showinfo("Upload Successful", f"✓ {message}\n\nData uploaded to MongoDB Atlas Cloud")
        else:
            messagebox.showerror("Upload Failed", f"✗ {message}\n\nPlease check your internet connection and try again.")



if __name__ == "__main__":
    app = BluetoothAttendanceApp()
    app.mainloop()
