# Installation Guide - Waymaker Marine Digital Preflight Checklist

## System Requirements

- **Operating System**: macOS 10.14+, Windows 10+, or Linux
- **Python**: Version 3.8 or higher
- **RAM**: 512 MB minimum
- **Disk Space**: 50 MB
- **Internet**: Required for email functionality

## Installation Methods

### Method 1: Quick Install (Recommended for Mac)

1. **Download the application folder** to your desired location
2. **Open Terminal** and navigate to the folder:
   ```bash
   cd "/Users/napoleondeciutiis/Library/Mobile Documents/com~apple~CloudDocs/WAYMAKER MARINE/CODING/waymaker-preflight-app"
   ```
3. **Make the launcher executable**:
   ```bash
   chmod +x run_app.sh
   ```
4. **Double-click `run_app.sh`** to launch

### Method 2: Manual Python Launch

1. **Open Terminal/Command Prompt**
2. **Navigate to the application folder**:
   ```bash
   cd path/to/waymaker-preflight-app
   ```
3. **Run the application**:
   ```bash
   python3 preflight_checklist.py
   ```

### Method 3: Create Desktop Shortcut (Mac)

1. **Open Automator** (Applications → Automator)
2. **Create New Document** → **Application**
3. **Add "Run Shell Script" action**
4. **Enter the following**:
   ```bash
   cd "/Users/napoleondeciutiis/Library/Mobile Documents/com~apple~CloudDocs/WAYMAKER MARINE/CODING/waymaker-preflight-app"
   python3 preflight_checklist.py
   ```
5. **Save as** "Waymaker Checklist" to Desktop
6. **Double-click the icon** to launch

### Method 4: Create Desktop Shortcut (Windows)

1. **Right-click on Desktop** → **New** → **Shortcut**
2. **Enter location**:
   ```
   python "C:\path\to\waymaker-preflight-app\preflight_checklist.py"
   ```
3. **Name it** "Waymaker Checklist"
4. **Click Finish**

## Verifying Python Installation

### Check if Python is installed:

**Mac/Linux:**
```bash
python3 --version
```

**Windows:**
```cmd
python --version
```

### Installing Python (if needed):

**Mac:**
1. Download from https://www.python.org/downloads/
2. Or use Homebrew: `brew install python3`

**Windows:**
1. Download from https://www.python.org/downloads/
2. **Important**: Check "Add Python to PATH" during installation

**Linux:**
```bash
sudo apt-get update
sudo apt-get install python3 python3-tk
```

## Initial Configuration

### 1. Launch the Application

```bash
python3 preflight_checklist.py
```

### 2. Configure Email Settings

Click **Settings** button and enter:

- **Admin Email**: `admin@waymakerboats.com` (or your admin email)
- **SMTP Server**: `smtp.gmail.com` (for Gmail)
- **SMTP Port**: `587`
- **SMTP Username**: Your email address
- **SMTP Password**: Your app password

### 3. Test Email Functionality

1. Fill in a test checklist
2. Click "Submit & Email Checklist"
3. Verify email is received at admin address

## Email Provider Setup

### Gmail Setup (Recommended)

1. **Enable 2-Factor Authentication**:
   - Go to https://myaccount.google.com/security
   - Enable 2-Step Verification

2. **Generate App Password**:
   - Go to https://myaccount.google.com/apppasswords
   - Select "Mail" and "Other (Custom name)"
   - Name it "Waymaker Checklist"
   - Copy the 16-character password
   - Use this password in the app settings

3. **Settings to use**:
   - SMTP Server: `smtp.gmail.com`
   - SMTP Port: `587`
   - Username: Your Gmail address
   - Password: The 16-character app password

### Microsoft Outlook/Office 365

1. **Settings**:
   - SMTP Server: `smtp.office365.com`
   - SMTP Port: `587`
   - Username: Your Outlook email
   - Password: Your Outlook password

2. **Note**: May require app password if 2FA is enabled

### Yahoo Mail

1. **Generate App Password**:
   - Go to Account Security
   - Generate app password for "Mail"

2. **Settings**:
   - SMTP Server: `smtp.mail.yahoo.com`
   - SMTP Port: `587`
   - Username: Your Yahoo email
   - Password: App password

### Custom SMTP Server

Contact your email provider for:
- SMTP server address
- SMTP port (usually 587 for TLS or 465 for SSL)
- Authentication requirements

## Deployment for Multiple Vessels

### Option 1: Shared Installation

1. **Install on a shared computer** at the dock/marina
2. **Configure with admin email**
3. **Train all captains** on usage
4. **Each captain enters their info** per voyage

### Option 2: Individual Installations

1. **Install on each captain's device**
2. **All installations use same admin email**
3. **Each captain has their own copy**
4. **Checklists centralized via email**

### Option 3: Tablet Deployment

1. **Install Python on iPad/Android tablet** (using Pythonista or similar)
2. **Mount tablet in vessel**
3. **Use for all preflight checks**
4. **Automatic sync via email**

## Network Deployment

### For Fleet Management:

1. **Set up central email account** (e.g., fleet@waymakerboats.com)
2. **Install app on all vessels**
3. **Configure all installations** to send to fleet email
4. **Set up email rules** to organize by vessel/captain
5. **Archive checklists** for compliance records

## Troubleshooting Installation

### "Python not found" error

**Mac/Linux:**
```bash
which python3
# If empty, install Python from python.org
```

**Windows:**
```cmd
where python
# If not found, reinstall Python with "Add to PATH" checked
```

### "tkinter not found" error

**Mac:**
```bash
brew install python-tk
```

**Linux:**
```bash
sudo apt-get install python3-tk
```

**Windows:**
- Reinstall Python with "tcl/tk and IDLE" option checked

### "Permission denied" error

**Mac/Linux:**
```bash
chmod +x run_app.sh
chmod +x preflight_checklist.py
```

### Email not sending

1. **Check firewall** - Allow port 587 outbound
2. **Verify credentials** - Test login to email provider
3. **Check spam folder** - First emails may be filtered
4. **Try different provider** - Test with Gmail if issues persist

## Updating the Application

### To update to a new version:

1. **Backup your config.json** file
2. **Backup completed_checklists/** folder
3. **Replace application files** with new version
4. **Restore config.json** and checklists
5. **Test functionality**

## Uninstallation

### To remove the application:

1. **Backup any important checklists** from `completed_checklists/`
2. **Delete the application folder**
3. **Remove any desktop shortcuts** created
4. **Remove any Automator apps** created

## Security Recommendations

### For Production Use:

1. **Use app passwords**, not regular passwords
2. **Restrict access** to config.json file
3. **Use HTTPS** for any web-based deployments
4. **Regularly backup** completed checklists
5. **Keep Python updated** for security patches
6. **Use dedicated email** for checklist submissions
7. **Enable email encryption** if handling sensitive data

## Performance Optimization

### For faster startup:

1. **Use SSD** for installation location
2. **Close unnecessary applications** before running
3. **Ensure adequate RAM** (512 MB minimum)
4. **Keep Python updated** to latest stable version

## Multi-User Setup

### For shared computer:

1. **Create separate user accounts** per captain
2. **Each user has own config.json**
3. **Shared completed_checklists/** folder
4. **Set folder permissions** appropriately

## Backup Strategy

### Recommended backup schedule:

1. **Daily**: Automatic via email to admin
2. **Weekly**: Copy completed_checklists/ to external drive
3. **Monthly**: Archive old checklists to cloud storage
4. **Quarterly**: Full system backup including config

## Support Resources

- **Installation Help**: tech@waymakerboats.com
- **Email Setup**: support@waymakerboats.com
- **Training**: training@waymakerboats.com
- **Python Help**: https://www.python.org/about/help/

## Next Steps

After installation:

1. ✅ Read the **QUICK_START.md** guide
2. ✅ Review the **README.md** for full documentation
3. ✅ Complete a test checklist
4. ✅ Verify email delivery
5. ✅ Train all captains on usage

---

**Installation complete! Ready for safe boating operations.** 🚤⚓
