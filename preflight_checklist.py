#!/usr/bin/env python3
"""
Waymaker Marine - Digital Preflight Checklist Application
A comprehensive preflight checklist system for hydrofoil vessels
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime
import json
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os
from pathlib import Path


class PreflightChecklistApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Waymaker Marine - Digital Preflight Checklist")
        self.root.geometry("1200x800")
        
        # Load configuration
        self.config = self.load_config()
        
        # Checklist data structure
        self.checklist_items = self.initialize_checklist()
        self.checkbox_vars = {}
        
        # Create UI
        self.create_ui()
        
    def load_config(self):
        """Load configuration from config.json"""
        config_path = Path(__file__).parent / "config.json"
        if config_path.exists():
            with open(config_path, 'r') as f:
                return json.load(f)
        else:
            # Default configuration
            return {
                "admin_email": "admin@waymakerboats.com",
                "smtp_server": "smtp.gmail.com",
                "smtp_port": 587,
                "smtp_username": "",
                "smtp_password": "",
                "company_name": "Waymaker Marine",
                "save_local_copy": True,
                "local_save_path": "completed_checklists"
            }
    
    def initialize_checklist(self):
        """Initialize the checklist items organized by category"""
        return {
            "Documentation & Compliance": [
                "Certificate of Documentation or State Registration current and aboard",
                "Captain's License/Certification valid and present",
                "Vessel Insurance current and documentation aboard",
                "Passenger Manifest completed (if carrying passengers)",
                "Float Plan filed with appropriate party",
                "Weather Forecast reviewed and documented"
            ],
            "USCG Life Saving Equipment": [
                "PFDs (Life Jackets) - USCG approved for each person",
                "PFD Condition - No rips, tears, or waterlogging",
                "Throwable Device - Type IV USCG approved readily accessible",
                "Life Raft inspected and current (if offshore)"
            ],
            "Fire Safety": [
                "Fire Extinguishers - USCG approved, mounted, and charged",
                "Fire Extinguisher Inspection Tags current",
                "Fire Extinguisher Accessibility - unobstructed",
                "Engine Room Fire Suppression tested (if equipped)"
            ],
            "Visual Distress Signals": [
                "Daytime Signals - 3 orange smoke signals or flag",
                "Nighttime Signals - 3 red flares",
                "VDS Expiration Dates checked and current",
                "VDS Storage - dry and accessible"
            ],
            "Sound & Navigation Devices": [
                "Horn/Whistle - operational and audible",
                "Navigation Lights - all operational (red, green, white, stern)",
                "Anchor Light - operational",
                "Navigation Light Spare Bulbs aboard"
            ],
            "Communication Equipment": [
                "VHF Marine Radio - operational, channel 16 monitored",
                "EPIRB - registered and operational",
                "Cell Phone - charged with waterproof case",
                "Backup Communication Device available"
            ],
            "Navigation & Charts": [
                "GPS/Chart Plotter - operational with current charts",
                "Compass - operational and deviation card current",
                "Backup Navigation - paper charts for operating area",
                "Depth Sounder - operational and calibrated",
                "Radar operational (if equipped)",
                "AIS operational and transmitting (if equipped)"
            ],
            "Hull & Structural Integrity": [
                "Hull Condition - no cracks, damage, or delamination",
                "Through-Hull Fittings - secure, no leaks",
                "Bilge - dry or minimal water, no oil/fuel smell",
                "Bilge Pump - operational (manual and automatic)",
                "High Water Alarm - tested and operational",
                "Hatches & Ports - secure, gaskets intact, no leaks"
            ],
            "Hydrofoil System": [
                "Foil Surfaces - inspected for damage, cracks, or corrosion",
                "Foil Leading Edges - smooth, no nicks or deformation",
                "Foil Trailing Edges - intact and undamaged",
                "Foil Attachment Points - secure, no play or looseness",
                "Foil Struts - inspected for cracks or stress fractures",
                "Hydraulic/Mechanical Foil Controls - operational, no leaks",
                "Foil Position Sensors - calibrated and operational",
                "Foil Retraction System - tested (if applicable)"
            ],
            "Propulsion System - Engine": [
                "Engine Oil Level - checked and topped off",
                "Engine Coolant Level - checked and topped off",
                "Transmission Fluid - level checked",
                "Fuel Level - adequate for voyage + reserve",
                "Fuel Quality - no water or contamination",
                "Fuel Lines - inspected for leaks or cracks",
                "Engine Belts - tension and condition checked",
                "Engine Hoses - no cracks, leaks, or soft spots",
                "Battery Connections - clean and tight",
                "Battery Charge - adequate voltage"
            ],
            "Engine Start & Operation": [
                "Engine Compartment Ventilation - blowers run 4+ minutes",
                "Engine Start - smooth start, no unusual sounds",
                "Engine Idle - smooth and stable",
                "Oil Pressure - normal range immediately after start",
                "Engine Temperature - normal operating range",
                "Charging System - alternator charging properly",
                "Engine Alarms - all systems normal, no warning lights",
                "Throttle Response - smooth and responsive",
                "Transmission Engagement - smooth forward and reverse"
            ],
            "Propulsion Components": [
                "Propeller - no damage, secure mounting",
                "Shaft/Coupling - no excessive play or vibration",
                "Rudder - full range of motion, no binding",
                "Steering System - responsive, no excessive play",
                "Trim Tabs operational (if equipped)"
            ],
            "Electrical Systems": [
                "Main Battery Switch - operational",
                "Circuit Breakers/Fuses - all in good condition",
                "Wiring - no exposed or damaged wires",
                "Electrical Panel - all gauges operational",
                "Shore Power Disconnect - disconnected before departure"
            ],
            "Emergency Equipment": [
                "First Aid Kit - stocked and current",
                "Emergency Toolkit - basic tools aboard",
                "Spare Parts Kit - critical spares available",
                "Flashlights - operational with spare batteries",
                "Emergency Drinking Water - adequate supply",
                "Boat Hook - aboard and accessible",
                "Soft Wooden Plugs - various sizes for hull breaches",
                "Manual Bilge Pump - operational"
            ],
            "Weather & Environmental": [
                "Current Weather - acceptable for vessel capabilities",
                "Wind Speed - within safe operating limits",
                "Wave Height - within safe operating limits",
                "Visibility - adequate for safe navigation",
                "Tide & Current - checked and noted",
                "Storm Forecast - no severe weather expected"
            ],
            "Hydrofoil-Specific Pre-Flight": [
                "Foil Control System - hydraulic pressure normal",
                "Foil Angle Indicators - calibrated and zeroed",
                "Automatic Foil Control - tested (if equipped)",
                "Manual Override - tested and functional",
                "Ride Control Computer - operational, no error codes",
                "Takeoff Speed - confirmed for current load",
                "Weight Distribution - passengers/cargo properly distributed",
                "Center of Gravity - within acceptable range",
                "Maximum Wave Height for Foiling - conditions within limits",
                "Minimum Depth for Foiling - route checked for clearance"
            ],
            "Final Checks": [
                "All Passengers Accounted For - count verified",
                "All Gear Secured - no loose items on deck",
                "Dock Lines Ready - prepared for cast off",
                "Engine Room Checked - no leaks, unusual sounds, or smells",
                "Bilge Final Check - dry or minimal water",
                "All Hatches Secured - confirmed closed",
                "Swim Platform Clear - no personnel or obstructions",
                "VHF Radio Check - communication verified"
            ]
        }
    
    def create_ui(self):
        """Create the main user interface"""
        # Create main container with scrollbar
        main_container = ttk.Frame(self.root)
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Create canvas and scrollbar
        canvas = tk.Canvas(main_container)
        scrollbar = ttk.Scrollbar(main_container, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Header
        header_frame = ttk.Frame(scrollable_frame)
        header_frame.pack(fill=tk.X, padx=10, pady=10)
        
        title_label = ttk.Label(
            header_frame,
            text="WAYMAKER MARINE - DIGITAL PREFLIGHT CHECKLIST",
            font=("Helvetica", 16, "bold")
        )
        title_label.pack()
        
        # Vessel and Captain Information Section
        info_frame = ttk.LabelFrame(scrollable_frame, text="Vessel & Captain Information", padding=10)
        info_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Create input fields
        self.vessel_name_var = tk.StringVar()
        self.vessel_serial_var = tk.StringVar()
        self.captain_name_var = tk.StringVar()
        self.captain_license_var = tk.StringVar()
        self.num_passengers_var = tk.StringVar()
        self.departure_time_var = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d %H:%M"))
        self.expected_return_var = tk.StringVar()
        self.destination_var = tk.StringVar()
        
        # Grid layout for info fields
        ttk.Label(info_frame, text="Vessel Name:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=2)
        ttk.Entry(info_frame, textvariable=self.vessel_name_var, width=30).grid(row=0, column=1, padx=5, pady=2)
        
        ttk.Label(info_frame, text="Vessel Serial Number:").grid(row=0, column=2, sticky=tk.W, padx=5, pady=2)
        ttk.Entry(info_frame, textvariable=self.vessel_serial_var, width=30).grid(row=0, column=3, padx=5, pady=2)
        
        ttk.Label(info_frame, text="Captain Name:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=2)
        ttk.Entry(info_frame, textvariable=self.captain_name_var, width=30).grid(row=1, column=1, padx=5, pady=2)
        
        ttk.Label(info_frame, text="Captain License #:").grid(row=1, column=2, sticky=tk.W, padx=5, pady=2)
        ttk.Entry(info_frame, textvariable=self.captain_license_var, width=30).grid(row=1, column=3, padx=5, pady=2)
        
        ttk.Label(info_frame, text="Number of Passengers:").grid(row=2, column=0, sticky=tk.W, padx=5, pady=2)
        ttk.Entry(info_frame, textvariable=self.num_passengers_var, width=30).grid(row=2, column=1, padx=5, pady=2)
        
        ttk.Label(info_frame, text="Departure Time:").grid(row=2, column=2, sticky=tk.W, padx=5, pady=2)
        ttk.Entry(info_frame, textvariable=self.departure_time_var, width=30).grid(row=2, column=3, padx=5, pady=2)
        
        # Float Plan Section
        float_plan_frame = ttk.LabelFrame(scrollable_frame, text="Float Plan", padding=10)
        float_plan_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(float_plan_frame, text="Destination:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=2)
        ttk.Entry(float_plan_frame, textvariable=self.destination_var, width=40).grid(row=0, column=1, padx=5, pady=2)
        
        ttk.Label(float_plan_frame, text="Expected Return:").grid(row=0, column=2, sticky=tk.W, padx=5, pady=2)
        ttk.Entry(float_plan_frame, textvariable=self.expected_return_var, width=30).grid(row=0, column=3, padx=5, pady=2)
        
        ttk.Label(float_plan_frame, text="Route/Notes:").grid(row=1, column=0, sticky=tk.NW, padx=5, pady=2)
        self.float_plan_notes = scrolledtext.ScrolledText(float_plan_frame, height=3, width=80)
        self.float_plan_notes.grid(row=1, column=1, columnspan=3, padx=5, pady=2)
        
        # Checklist Items
        checklist_frame = ttk.LabelFrame(scrollable_frame, text="Preflight Checklist Items", padding=10)
        checklist_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Create checkboxes for each category
        for category, items in self.checklist_items.items():
            # Category header
            category_label = ttk.Label(
                checklist_frame,
                text=category,
                font=("Helvetica", 11, "bold"),
                foreground="#003366"
            )
            category_label.pack(anchor=tk.W, pady=(10, 5))
            
            # Items in category
            for item in items:
                var = tk.BooleanVar()
                self.checkbox_vars[f"{category}::{item}"] = var
                cb = ttk.Checkbutton(checklist_frame, text=item, variable=var)
                cb.pack(anchor=tk.W, padx=20)
        
        # Notes Section
        notes_frame = ttk.LabelFrame(scrollable_frame, text="Additional Notes / Issues", padding=10)
        notes_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.notes_text = scrolledtext.ScrolledText(notes_frame, height=5, width=80)
        self.notes_text.pack(fill=tk.X, padx=5, pady=5)
        
        # Buttons
        button_frame = ttk.Frame(scrollable_frame)
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Button(
            button_frame,
            text="Submit & Email Checklist",
            command=self.submit_checklist
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            button_frame,
            text="Save Draft",
            command=self.save_draft
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            button_frame,
            text="Clear Form",
            command=self.clear_form
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            button_frame,
            text="Settings",
            command=self.open_settings
        ).pack(side=tk.RIGHT, padx=5)
        
        # Pack canvas and scrollbar
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Enable mouse wheel scrolling
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        canvas.bind_all("<MouseWheel>", _on_mousewheel)
    
    def validate_form(self):
        """Validate that required fields are filled"""
        if not self.vessel_name_var.get():
            messagebox.showerror("Validation Error", "Vessel Name is required")
            return False
        if not self.vessel_serial_var.get():
            messagebox.showerror("Validation Error", "Vessel Serial Number is required")
            return False
        if not self.captain_name_var.get():
            messagebox.showerror("Validation Error", "Captain Name is required")
            return False
        if not self.captain_license_var.get():
            messagebox.showerror("Validation Error", "Captain License Number is required")
            return False
        
        # Check if all items are checked
        unchecked_items = []
        for key, var in self.checkbox_vars.items():
            if not var.get():
                unchecked_items.append(key.split("::")[1])
        
        if unchecked_items:
            response = messagebox.askyesno(
                "Incomplete Checklist",
                f"{len(unchecked_items)} items are not checked.\n\n"
                "Are you sure you want to submit an incomplete checklist?\n\n"
                "This may indicate the vessel is not ready for departure."
            )
            if not response:
                return False
        
        return True
    
    def generate_checklist_report(self):
        """Generate a formatted text report of the checklist"""
        report = []
        report.append("=" * 80)
        report.append("WAYMAKER MARINE - DIGITAL PREFLIGHT CHECKLIST")
        report.append("=" * 80)
        report.append("")
        
        # Vessel Information
        report.append("VESSEL INFORMATION")
        report.append("-" * 80)
        report.append(f"Vessel Name: {self.vessel_name_var.get()}")
        report.append(f"Vessel Serial Number: {self.vessel_serial_var.get()}")
        report.append(f"Captain Name: {self.captain_name_var.get()}")
        report.append(f"Captain License #: {self.captain_license_var.get()}")
        report.append(f"Number of Passengers: {self.num_passengers_var.get()}")
        report.append(f"Departure Time: {self.departure_time_var.get()}")
        report.append("")
        
        # Float Plan
        report.append("FLOAT PLAN")
        report.append("-" * 80)
        report.append(f"Destination: {self.destination_var.get()}")
        report.append(f"Expected Return: {self.expected_return_var.get()}")
        report.append(f"Route/Notes: {self.float_plan_notes.get('1.0', tk.END).strip()}")
        report.append("")
        
        # Checklist Items
        report.append("CHECKLIST ITEMS")
        report.append("-" * 80)
        
        total_items = 0
        checked_items = 0
        
        for category, items in self.checklist_items.items():
            report.append(f"\n{category}")
            report.append("-" * 40)
            for item in items:
                total_items += 1
                key = f"{category}::{item}"
                status = "✓" if self.checkbox_vars[key].get() else "✗"
                if self.checkbox_vars[key].get():
                    checked_items += 1
                report.append(f"  [{status}] {item}")
        
        report.append("")
        report.append("=" * 80)
        report.append(f"COMPLETION STATUS: {checked_items}/{total_items} items checked ({(checked_items/total_items)*100:.1f}%)")
        report.append("=" * 80)
        report.append("")
        
        # Additional Notes
        notes = self.notes_text.get('1.0', tk.END).strip()
        if notes:
            report.append("ADDITIONAL NOTES / ISSUES")
            report.append("-" * 80)
            report.append(notes)
            report.append("")
        
        # Signature
        report.append("CAPTAIN'S DECLARATION")
        report.append("-" * 80)
        report.append(f"I, {self.captain_name_var.get()}, certify that I have completed this")
        report.append("pre-departure checklist and that the vessel is seaworthy and ready")
        report.append("for safe operation.")
        report.append("")
        report.append(f"Date/Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append("")
        report.append("=" * 80)
        
        return "\n".join(report)
    
    def save_local_copy(self, report):
        """Save a local copy of the checklist"""
        if self.config.get("save_local_copy", True):
            save_path = Path(self.config.get("local_save_path", "completed_checklists"))
            save_path.mkdir(exist_ok=True)
            
            filename = f"checklist_{self.vessel_serial_var.get()}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            filepath = save_path / filename
            
            with open(filepath, 'w') as f:
                f.write(report)
            
            return filepath
        return None
    
    def send_email(self, report):
        """Send the checklist via email"""
        try:
            # Email configuration
            sender_email = self.config.get("smtp_username")
            receiver_email = self.config.get("admin_email")
            password = self.config.get("smtp_password")
            
            if not sender_email or not password:
                messagebox.showwarning(
                    "Email Not Configured",
                    "Email settings are not configured. Please update settings.\n\n"
                    "The checklist has been saved locally."
                )
                return False
            
            # Create message
            message = MIMEMultipart()
            message["From"] = sender_email
            message["To"] = receiver_email
            message["Subject"] = f"Preflight Checklist - {self.vessel_name_var.get()} - {datetime.now().strftime('%Y-%m-%d %H:%M')}"
            
            # Add body
            body = f"Preflight checklist completed for vessel {self.vessel_name_var.get()}.\n\n"
            body += "See attached report for details.\n\n"
            body += "---\n"
            body += report
            
            message.attach(MIMEText(body, "plain"))
            
            # Connect and send
            server = smtplib.SMTP(self.config.get("smtp_server"), self.config.get("smtp_port"))
            server.starttls()
            server.login(sender_email, password)
            server.send_message(message)
            server.quit()
            
            return True
            
        except Exception as e:
            messagebox.showerror("Email Error", f"Failed to send email:\n{str(e)}")
            return False
    
    def submit_checklist(self):
        """Submit the completed checklist"""
        if not self.validate_form():
            return
        
        # Generate report
        report = self.generate_checklist_report()
        
        # Save local copy
        filepath = self.save_local_copy(report)
        
        # Send email
        email_sent = self.send_email(report)
        
        # Show success message
        if email_sent:
            messagebox.showinfo(
                "Checklist Submitted",
                f"Preflight checklist has been completed and emailed to admin.\n\n"
                f"Local copy saved to:\n{filepath}"
            )
        else:
            messagebox.showinfo(
                "Checklist Saved",
                f"Preflight checklist has been saved locally:\n{filepath}\n\n"
                "Email was not sent. Please check email settings."
            )
        
        # Ask if user wants to clear form
        if messagebox.askyesno("Clear Form", "Would you like to clear the form for a new checklist?"):
            self.clear_form()
    
    def save_draft(self):
        """Save a draft of the current checklist"""
        draft_path = Path("drafts")
        draft_path.mkdir(exist_ok=True)
        
        draft_data = {
            "vessel_name": self.vessel_name_var.get(),
            "vessel_serial": self.vessel_serial_var.get(),
            "captain_name": self.captain_name_var.get(),
            "captain_license": self.captain_license_var.get(),
            "num_passengers": self.num_passengers_var.get(),
            "departure_time": self.departure_time_var.get(),
            "expected_return": self.expected_return_var.get(),
            "destination": self.destination_var.get(),
            "float_plan_notes": self.float_plan_notes.get('1.0', tk.END).strip(),
            "notes": self.notes_text.get('1.0', tk.END).strip(),
            "checklist": {key: var.get() for key, var in self.checkbox_vars.items()}
        }
        
        filename = f"draft_{self.vessel_serial_var.get() or 'unnamed'}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        filepath = draft_path / filename
        
        with open(filepath, 'w') as f:
            json.dump(draft_data, f, indent=2)
        
        messagebox.showinfo("Draft Saved", f"Draft saved to:\n{filepath}")
    
    def clear_form(self):
        """Clear all form fields"""
        self.vessel_name_var.set("")
        self.vessel_serial_var.set("")
        self.captain_name_var.set("")
        self.captain_license_var.set("")
        self.num_passengers_var.set("")
        self.departure_time_var.set(datetime.now().strftime("%Y-%m-%d %H:%M"))
        self.expected_return_var.set("")
        self.destination_var.set("")
        self.float_plan_notes.delete('1.0', tk.END)
        self.notes_text.delete('1.0', tk.END)
        
        for var in self.checkbox_vars.values():
            var.set(False)
    
    def open_settings(self):
        """Open settings dialog"""
        settings_window = tk.Toplevel(self.root)
        settings_window.title("Email Settings")
        settings_window.geometry("500x400")
        
        # Settings frame
        settings_frame = ttk.Frame(settings_window, padding=20)
        settings_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(settings_frame, text="Email Configuration", font=("Helvetica", 12, "bold")).pack(pady=10)
        
        # Admin Email
        ttk.Label(settings_frame, text="Admin Email:").pack(anchor=tk.W, pady=2)
        admin_email_var = tk.StringVar(value=self.config.get("admin_email", ""))
        ttk.Entry(settings_frame, textvariable=admin_email_var, width=50).pack(pady=2)
        
        # SMTP Server
        ttk.Label(settings_frame, text="SMTP Server:").pack(anchor=tk.W, pady=2)
        smtp_server_var = tk.StringVar(value=self.config.get("smtp_server", "smtp.gmail.com"))
        ttk.Entry(settings_frame, textvariable=smtp_server_var, width=50).pack(pady=2)
        
        # SMTP Port
        ttk.Label(settings_frame, text="SMTP Port:").pack(anchor=tk.W, pady=2)
        smtp_port_var = tk.StringVar(value=str(self.config.get("smtp_port", 587)))
        ttk.Entry(settings_frame, textvariable=smtp_port_var, width=50).pack(pady=2)
        
        # SMTP Username
        ttk.Label(settings_frame, text="SMTP Username (Email):").pack(anchor=tk.W, pady=2)
        smtp_username_var = tk.StringVar(value=self.config.get("smtp_username", ""))
        ttk.Entry(settings_frame, textvariable=smtp_username_var, width=50).pack(pady=2)
        
        # SMTP Password
        ttk.Label(settings_frame, text="SMTP Password:").pack(anchor=tk.W, pady=2)
        smtp_password_var = tk.StringVar(value=self.config.get("smtp_password", ""))
        password_entry = ttk.Entry(settings_frame, textvariable=smtp_password_var, width=50, show="*")
        password_entry.pack(pady=2)
        
        # Info label
        info_label = ttk.Label(
            settings_frame,
            text="Note: For Gmail, use an App Password instead of your regular password.\n"
                 "Enable 2-factor authentication and generate an App Password in your Google Account settings.",
            wraplength=450,
            foreground="gray"
        )
        info_label.pack(pady=10)
        
        def save_settings():
            self.config["admin_email"] = admin_email_var.get()
            self.config["smtp_server"] = smtp_server_var.get()
            self.config["smtp_port"] = int(smtp_port_var.get())
            self.config["smtp_username"] = smtp_username_var.get()
            self.config["smtp_password"] = smtp_password_var.get()
            
            # Save to config file
            config_path = Path(__file__).parent / "config.json"
            with open(config_path, 'w') as f:
                json.dump(self.config, f, indent=2)
            
            messagebox.showinfo("Settings Saved", "Email settings have been saved successfully.")
            settings_window.destroy()
        
        # Save button
        ttk.Button(settings_frame, text="Save Settings", command=save_settings).pack(pady=10)


def main():
    root = tk.Tk()
    app = PreflightChecklistApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()