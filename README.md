# Waymaker Marine - Digital Preflight Checklist Application

A comprehensive digital preflight checklist system for Waymaker hydrofoil vessels with automatic email reporting to administrators.

## Features

- **Complete Digital Checklist**: Over 100 checklist items organized by category
- **Vessel Information Management**: Track vessel name, serial number, captain details, and passenger count
- **Float Plan Integration**: Document destination, expected return time, and route notes
- **Automatic Email Reporting**: Sends completed checklists to admin email
- **Local Backup**: Automatically saves completed checklists locally
- **Draft Saving**: Save incomplete checklists and resume later
- **USCG Compliance**: Includes all Coast Guard required safety checks
- **Hydrofoil-Specific Checks**: Dedicated sections for hydrofoil system verification
- **User-Friendly GUI**: Clean, scrollable interface built with tkinter

## Requirements

- Python 3.8 or higher
- tkinter (included with Python)
- Standard Python libraries (smtplib, json, datetime, pathlib)

## Installation

1. **Clone or download the application files**

2. **Ensure Python 3.8+ is installed**
   ```bash
   python3 --version
   ```

3. **No additional packages required** - Uses Python standard library only

## Configuration

### Email Setup

1. **Launch the application**
   ```bash
   python3 preflight_checklist.py
   ```

2. **Click "Settings" button**

3. **Configure email settings:**
   - **Admin Email**: Email address to receive completed checklists
   - **SMTP Server**: Your email provider's SMTP server (default: smtp.gmail.com)
   - **SMTP Port**: Usually 587 for TLS (default: 587)
   - **SMTP Username**: Your email address
   - **SMTP Password**: Your email password or app password

### Gmail Setup (Recommended)

For Gmail users, you need to use an **App Password** instead of your regular password:

1. Enable 2-Factor Authentication on your Google Account
2. Go to Google Account Settings → Security → 2-Step Verification
3. Scroll down to "App passwords"
4. Generate a new app password for "Mail"
5. Use this 16-character password in the application settings

### Alternative Email Providers

**Outlook/Office 365:**
- SMTP Server: smtp.office365.com
- SMTP Port: 587

**Yahoo Mail:**
- SMTP Server: smtp.mail.yahoo.com
- SMTP Port: 587

**Custom SMTP:**
- Contact your email provider for SMTP settings

## Usage

### Starting the Application

```bash
cd waymaker-preflight-app
python3 preflight_checklist.py
```

### Completing a Checklist

1. **Fill in Vessel Information:**
   - Vessel Name
   - Vessel Serial Number
   - Captain Name
   - Captain License Number
   - Number of Passengers
   - Departure Time (auto-filled with current time)

2. **Complete Float Plan:**
   - Destination
   - Expected Return Time
   - Route/Notes

3. **Check All Applicable Items:**
   - Go through each category systematically
   - Check each item as you verify it
   - The system will warn if items are unchecked

4. **Add Notes (Optional):**
   - Document any issues or special conditions
   - Note maintenance items discovered

5. **Submit Checklist:**
   - Click "Submit & Email Checklist"
   - Checklist is emailed to admin
   - Local copy saved automatically

### Saving Drafts

- Click "Save Draft" to save progress
- Drafts are saved to the `drafts/` folder
- Resume later by manually loading the JSON file

### Clearing the Form

- Click "Clear Form" to reset all fields
- Useful when starting a new checklist

## File Structure

```
waymaker-preflight-app/
├── preflight_checklist.py    # Main application
├── config.json                # Email and app configuration
├── requirements.txt           # Python dependencies
├── README.md                  # This file
├── completed_checklists/      # Saved completed checklists (auto-created)
└── drafts/                    # Saved draft checklists (auto-created)
```

## Checklist Categories

The application includes the following categories:

1. **Documentation & Compliance** - Licenses, registrations, permits
2. **USCG Life Saving Equipment** - PFDs, life rafts, throwable devices
3. **Fire Safety** - Fire extinguishers and suppression systems
4. **Visual Distress Signals** - Flares, smoke signals, flags
5. **Sound & Navigation Devices** - Horns, lights, signals
6. **Communication Equipment** - VHF radio, EPIRB, backup comms
7. **Navigation & Charts** - GPS, compass, charts, radar
8. **Hull & Structural Integrity** - Hull condition, bilge, hatches
9. **Hydrofoil System** - Foil surfaces, controls, sensors
10. **Propulsion System - Engine** - Oil, fuel, belts, batteries
11. **Engine Start & Operation** - Start-up checks, gauges, alarms
12. **Propulsion Components** - Propeller, shaft, rudder, steering
13. **Electrical Systems** - Batteries, breakers, wiring
14. **Emergency Equipment** - First aid, tools, spare parts
15. **Weather & Environmental** - Weather conditions, forecasts
16. **Hydrofoil-Specific Pre-Flight** - Foil controls, weight distribution
17. **Final Checks** - Last-minute verifications before departure

## Output Format

Completed checklists are saved as text files with the following format:

```
Filename: checklist_[SERIAL]_[YYYYMMDD_HHMMSS].txt

Contents:
- Header with vessel and captain information
- Float plan details
- Complete checklist with ✓/✗ status for each item
- Completion percentage
- Additional notes
- Captain's declaration with timestamp
```

## Security Notes

- **Never commit `config.json` with passwords** to version control
- Use app passwords instead of regular passwords when possible
- Store the application in a secure location
- Regularly backup completed checklists
- Consider encrypting sensitive configuration files

## Troubleshooting

### Email Not Sending

1. **Check email settings** in Settings dialog
2. **Verify SMTP credentials** are correct
3. **For Gmail**: Ensure you're using an App Password, not your regular password
4. **Check firewall**: Ensure port 587 is not blocked
5. **Test with a different email provider** if issues persist

### Application Won't Start

1. **Verify Python version**: `python3 --version` (must be 3.8+)
2. **Check tkinter installation**: `python3 -m tkinter`
3. **Review error messages** in terminal

### Checklist Not Saving Locally

1. **Check write permissions** in application directory
2. **Verify `config.json`** has correct `local_save_path`
3. **Check disk space** availability

## Customization

### Adding Checklist Items

Edit `preflight_checklist.py` and modify the `initialize_checklist()` method:

```python
def initialize_checklist(self):
    return {
        "Your Category Name": [
            "Checklist item 1",
            "Checklist item 2",
            # Add more items...
        ],
        # Add more categories...
    }
```

### Changing Email Template

Modify the `send_email()` method in `preflight_checklist.py` to customize the email format.

### Adding Company Logo

1. Install Pillow: `pip install pillow`
2. Add logo image to application directory
3. Modify the UI creation code to include the logo

## Support

For issues, questions, or feature requests, contact:
- **Waymaker Marine Support**: support@waymakerboats.com
- **Technical Issues**: tech@waymakerboats.com

## License

Copyright © 2025 Waymaker Marine. All rights reserved.

This software is proprietary and confidential. Unauthorized copying, distribution, or use is strictly prohibited.

## Version History

- **v1.0.0** (October 2025)
  - Initial release
  - Complete digital checklist with 100+ items
  - Email integration
  - Local backup functionality
  - Draft saving capability
  - Settings configuration

## Future Enhancements

Planned features for future releases:
- [ ] Load saved drafts from GUI
- [ ] PDF export of completed checklists
- [ ] Digital signature capture
- [ ] Photo attachment for issues
- [ ] Cloud backup integration
- [ ] Multi-vessel management
- [ ] Historical checklist review
- [ ] Maintenance tracking integration
- [ ] Mobile app version
- [ ] Offline mode with sync

---

**Safe Boating!** 🚤⚓
