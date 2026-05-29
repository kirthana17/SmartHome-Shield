import serial
import time

import smtplib
from email.message import EmailMessage

# Configuration
sender_email = "your_email@gmail.com"
receiver_email = "reciever_email@gmail.com"


# Create the email
msg = EmailMessage()
msg["Subject"] = "Alert Notification"
msg["From"] = sender_email
msg["To"] = receiver_email

# ── Configuration ───────────────────────────────────────
SERIAL_PORT = "COM3"  # Change to your actual COM port
BAUD_RATE = 9600


def sendEmailAlert(mailMSg):
    try:
        # Connect to Gmail's SMTP server
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, gmailapppassword)
            msg.set_content(f"{mailMSg}!!")
            server.send_message(msg)
        print("Email sent successfully!")
    except Exception as e:
        print(f"Error: {e}")

def connect_serial():
    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
        time.sleep(2)  # Wait for Arduino reset
        print(f"✅ Connected to Arduino on {SERIAL_PORT}")
        return ser
    except Exception as e:
        print(f"❌ Serial Error: {e}")
        return None

def main():
    ser = connect_serial()
    if not ser:
        return

    print("Reading Arduino data every 2s — Ctrl+C to stop.\n")

    try:
        while True:
            if ser.in_waiting > 0:
                line = ser.readline().decode('utf-8').strip()
                parts = line.split(',')

                if len(parts) == 4:
                    try:
                        temp = float(parts[0])
                        hum = float(parts[1])
                        # Adjust logic if your sensors are active-low
                        flame = parts[2] == "1"
                        motion = parts[3] == "1"
                        ts = int(time.time())

                        if temp > 50:
                            sendEmailAlert("ALARM - Temperature above 50C, Please check!!!")

                        if not flame:
                            sendEmailAlert("ALARM - Possible Fire Flame detected, Please check!!!")

                        if motion:
                            sendEmailAlert("ALARM - Motion Detected, Please check!!!")

                        # Console feedback (Matches your original style)
                        print(f"[{time.strftime('%H:%M:%S', time.localtime(ts))}] "
                              f"Temp={temp}°C  "
                              f"Hum={hum}%  "
                              f"Flame={'YES' if not flame else 'no '}  "
                              f"Motion={'YES' if motion else 'no '}")

                    except ValueError:
                        print("Skipping malformed serial line...")

            time.sleep(0.1)  # High-frequency check for serial buffer

    except KeyboardInterrupt:
        print("\nReader stopped.")
    finally:
        ser.close()

if __name__ == "__main__":
    main()