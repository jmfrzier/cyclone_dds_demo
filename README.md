# Cyclone DDS Python Demo

This project is a minimal **Data Distribution Service (DDS)** demo using **Eclipse Cyclone DDS** with Python bindings.

## Features

- 📨 Publisher that sends messages with sender name and counter
- 📥 Subscriber that receives and prints them
- 🔄 Built with Python 3 using `cyclonedds` bindings
- ✅ Reliable QoS enabled

---

## Installation

```bash
git clone https://github.com/yourusername/cyclone_dds_demo.git
cd cyclone_dds_demo
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

