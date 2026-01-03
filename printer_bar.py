import rumps
import requests
import json
import os

# Path for a simple config file in the user's home directory
CONFIG_PATH = os.path.expanduser("~/.klipper_bar_config.json")

class KlipperBarApp(rumps.App):
    def __init__(self):
        super(KlipperBarApp, self).__init__("🖨️ Initializing...")
        
        self.printer_ip = self.load_config()
        
        # Add a menu item to change the IP
        self.menu = ["Settings"]
        
        # Start the timer (10 seconds)
        self.timer = rumps.Timer(self.update_progress, 10)
        self.timer.start()

    def load_config(self):
        if os.path.exists(CONFIG_PATH):
            with open(CONFIG_PATH, 'r') as f:
                return json.load(f).get("ip", "192.168.1.XXX")
        return "192.168.1.XXX"

    def save_config(self, ip):
        with open(CONFIG_PATH, 'w') as f:
            json.dump({"ip": ip}, f)

    @rumps.clicked("Settings")
    def set_ip(self, _):
        window = rumps.Window(
            message="Enter your Klipper IP (e.g., 192.168.1.100)",
            title="Klipper Settings",
            default_text=self.printer_ip,
            ok="Save",
            cancel="Cancel"
        )
        response = window.run()
        if response.clicked:
            new_ip = response.text.strip()
            if new_ip:
                self.printer_ip = new_ip
                self.save_config(new_ip)
                self.update_progress(None) # Immediate update

    def update_progress(self, _):
        if self.printer_ip == "192.168.1.XXX":
            self.title = "🖨️ Set IP"
            return

        url = f"http://{self.printer_ip}:7125/printer/objects/query?virtual_sdcard"
        try:
            response = requests.get(url, timeout=2)
            if response.status_code == 200:
                data = response.json()
                progress = data['result']['status']['virtual_sdcard']['progress']
                percentage = int(progress * 100)
                self.title = f"🖨️ {percentage}%"
                if percentage == 100:
                    self.title = "✅ Finished!"
            else:
                self.title = "🖨️ Error"
        except Exception:
            self.title = "🖨️ Offline"

if __name__ == "__main__":
    KlipperBarApp().run()