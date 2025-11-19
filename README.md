# 🔐 Basic Port Scanner (Python)  
A fast and efficient multithreaded port scanner built using Python.  
This tool helps identify **open ports**, **running services**, and performs **banner grabbing** to detect server information — similar to lightweight Nmap functionality.

---

## 🚀 Features
- ✅ Scans ports **1 to 10,000**
- ✅ Multithreaded (20x faster)
- ✅ Detects common services (HTTP, SSH, FTP, MySQL, etc.)
- ✅ Banner grabbing for software identification
- ✅ Colored CLI output using Colorama
- ✅ Beginner-friendly cybersecurity project

---

## 🛠 Tech Used
- **Python 3**
- `socket` — network communication  
- `threading` — fast parallel scan  
- `colorama` — colored terminal output  

---

## 📦 Installation

### 1. Clone the repository
```bash
git clone https://github.com/your-username/port-scanner.git
cd port-scanner
````

### 2. Install required libraries

```bash
pip install colorama
```

---

## ▶️ How to Run

```bash
python scanner.py
```

Enter the target IP/domain when prompted:

```
Enter Target IP or Hostname: scanme.nmap.org
```

---

## 🧪 Example Output

```
[OPEN] Port 22 --> SSH | Banner: SSH-2.0-OpenSSH_8.2
[OPEN] Port 80 --> HTTP | Banner: Apache Server
[OPEN] Port 443 --> HTTPS | Banner: No banner
```

---

## 📡 How It Works (Brief Explanation)

### ✔ 1. Port Scanning

Attempts a TCP connection to each port.
If connection succeeds → port is **OPEN**.

### ✔ 2. Service Detection

Maps well-known ports to common services.

### ✔ 3. Banner Grabbing

Sends a request to fetch server metadata such as:

* SSH version
* Web server type (Apache/Nginx)
* FTP server info

---

## 📁 Project Structure

```
port-scanner/
│── scanner.py
│── README.md
```

---

## 🧰 Future Improvements

* Add GUI (Tkinter)
* Save scan results to a log file
* Add progress bar
* Add UDP port scanning
* Add OS fingerprinting (advanced)

---

## ⚠️ Legal Warning (Important)

This tool is for **educational purposes only**.
Only scan systems you **own** or have **written permission** to test.
Unauthorized scanning is illegal.

---

## 🏆 Author
 
**(Indrasena Reddy)**
Cybersecurity & Python Developer
