# Quick Start Guide - Waymaker Marine Digital Preflight Checklist

## First Time Setup (5 minutes)

### Step 1: Launch the Application

**Option A - Double-click launcher (Mac):**
```
Double-click: run_app.sh
```

**Option B - Terminal:**
```bash
cd waymaker-preflight-app
python3 preflight_checklist.py
```

### Step 2: Configure Email Settings

1. Click the **"Settings"** button (bottom right)
2. Enter your email configuration:
   - **Admin Email**: Where completed checklists will be sent
   - **SMTP Server**: `smtp.gmail.com` (for Gmail)
   - **SMTP Port**: `587`
   - **SMTP Username**: Your email address
   - **SMTP Password**: Your app password (see below)
3. Click **"Save Settings"**

### Step 3: Get Gmail App Password (If using Gmail)

1. Go to your Google Account: https://myaccount.google.com/
2. Click **Security** → **2-Step Verification** (enable if not already)
3. Scroll to **App passwords**
4. Select **Mail** and **Other (Custom name)**
5. Name it "Waymaker Checklist"
6. Copy the 16-character password
7. Paste into the application's SMTP Password field

---

## Daily Use (2-3 minutes per checklist)

### 1. Fill in Vessel Information
- Vessel Name: *e.g., "Waymaker 1"*
- Vessel Serial Number: *e.g., "WM-2024-001"*
- Captain Name: *Your name*
- Captain License #: *Your license number*
- Number of Passengers: *Count*
- Departure Time: *Auto-filled, adjust if needed*

### 2. Complete Float Plan
- Destination: *Where you're going*
- Expected Return: *When you'll be back*
- Route/Notes: *Brief description of route*

### 3. Go Through Checklist
- Work through each category systematically
- Check each box as you verify the item
- **Important**: Don't skip items - they're all critical for safety

### 4. Add Notes (If Needed)
- Document any issues found
- Note items needing maintenance
- Record special conditions

### 5. Submit
- Click **"Submit & Email Checklist"**
- Checklist is automatically emailed to admin
- Local copy saved in `completed_checklists/` folder
- Form can be cleared for next use

---

## Tips for Efficient Use

✅ **Pre-fill vessel info**: If using the same vessel daily, keep a draft with vessel info filled in

✅ **Systematic approach**: Go through categories in order - don't skip around

✅ **Save drafts**: If interrupted, click "Save Draft" to resume later

✅ **Review notes**: Check previous checklists for recurring issues

✅ **Don't rush**: This checklist ensures safety - take the time to do it right

---

## Troubleshooting

### "Email Not Configured" Warning
→ Click Settings and enter your email credentials

### Email Not Sending
→ For Gmail, ensure you're using an App Password, not your regular password
→ Check that 2-Factor Authentication is enabled on your Google Account

### Application Won't Start
→ Ensure Python 3.8+ is installed: `python3 --version`
→ Try running from terminal to see error messages

### Checklist Not Saving
→ Check that you have write permissions in the application folder

---

## Safety Reminders

⚠️ **Never skip the checklist** - It's designed to prevent accidents

⚠️ **All items matter** - Each check has a safety purpose

⚠️ **When in doubt, don't go out** - If something fails inspection, address it before departure

⚠️ **Document issues** - Use the notes section to record problems for maintenance

---

## Support Contacts

**Technical Support**: tech@waymakerboats.com
**Safety Questions**: safety@waymakerboats.com
**General Support**: support@waymakerboats.com

---

## Keyboard Shortcuts

- **Tab**: Move to next field
- **Space**: Check/uncheck checkbox (when focused)
- **Mouse Wheel**: Scroll through checklist

---

**Remember: A few minutes of checklist time can prevent hours of problems at sea!**

Safe boating! 🚤⚓
