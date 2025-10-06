# Installation Guide 🚀

Complete setup instructions for the Guardian Cybersecurity Engine on all platforms.

## 📋 System Requirements

### **Minimum Requirements**
- **Python**: 3.8 or higher
- **Memory**: 4GB RAM minimum
- **Storage**: 500MB available space
- **Network**: Administrative privileges for packet capture

### **Recommended Requirements**
- **Python**: 3.9 or higher
- **Memory**: 8GB RAM or more
- **Storage**: 2GB available space
- **CPU**: Multi-core processor for better performance
- **Network**: Dedicated network interface card

---

## 🐍 Python Installation

### **Windows**

```powershell
# Option 1: Download from python.org
# Visit https://www.python.org/downloads/windows/

# Option 2: Using Microsoft Store (Windows 10/11)
# Search for "Python" in Microsoft Store

# Option 3: Using Chocolatey
choco install python

# Verify installation
python --version
pip --version
```

### **macOS**

```bash
# Option 1: Download from python.org
# Visit https://www.python.org/downloads/macos/

# Option 2: Using Homebrew
brew install python3

# Verify installation
python3 --version
pip3 --version
```

### **Linux (Ubuntu/Debian)**

```bash
# Update package manager
sudo apt update

# Install Python 3 and pip
sudo apt install python3 python3-pip python3-venv

# Verify installation
python3 --version
pip3 --version
```

### **Linux (CentOS/RHEL/Fedora)**

```bash
# CentOS/RHEL
sudo yum install python3 python3-pip

# Fedora
sudo dnf install python3 python3-pip

# Verify installation
python3 --version
pip3 --version
```

---

## 🛡️ Guardian Engine Installation

### **Option 1: Quick Install (Recommended)**

```bash
# Clone the repository
git clone https://github.com/your-username/guardian-cybersecurity-engine.git
cd guardian-cybersecurity-engine

# Create virtual environment
python -m venv guardian_env

# Activate virtual environment
# Windows
guardian_env\Scripts\activate
# macOS/Linux
source guardian_env/bin/activate

# Install dependencies
pip install -r requirements.txt

# Test the installation
python quick_test_windows.py  # Windows
# or
python quick_test.py          # macOS/Linux
```

### **Option 2: Development Install**

```bash
# Clone with development dependencies
git clone https://github.com/your-username/guardian-cybersecurity-engine.git
cd guardian-cybersecurity-engine

# Create development environment
python -m venv dev_env
source dev_env/bin/activate  # macOS/Linux
# or
dev_env\Scripts\activate     # Windows

# Install with development dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Install in development mode
pip install -e .

# Run tests
python -m pytest tests/ -v
```

### **Option 3: Docker Install**

```bash
# Build Docker image
docker build -t guardian-cybersecurity .

# Run in container
docker run -it --net=host guardian-cybersecurity

# Or use docker-compose
docker-compose up -d
```

---

## 📦 Dependencies

### **Core Dependencies**

```python
# requirements.txt
numpy>=1.21.0              # Mathematical operations
scipy>=1.7.0                # Scientific computing
scapy>=2.4.5                # Network packet capture
psutil>=5.8.0               # System information
pandas>=1.3.0               # Data processing
matplotlib>=3.5.0           # Visualization
```

### **Optional Dependencies**

```python
# For advanced features
requests>=2.26.0             # HTTP requests
beautifulsoup4>=4.10.0       # Web scraping
scikit-learn>=1.0.0          # Machine learning
flask>=2.0.0                 # Web interface
```

### **Development Dependencies**

```python
# requirements-dev.txt
pytest>=6.2.0                # Testing framework
pytest-cov>=2.12.0           # Test coverage
black>=21.9.0                 # Code formatting
flake8>=3.9.0                 # Linting
mypy>=0.910                   # Type checking
sphinx>=4.2.0                 # Documentation
```

---

## 🔧 Configuration

### **Environment Setup**

```bash
# Create configuration directory
mkdir -p ~/.guardian
cp config/guardian_config.py ~/.guardian/config.py

# Edit configuration
nano ~/.guardian/config.py
```

### **Network Permissions**

#### **Windows**
```powershell
# Run as Administrator for packet capture
# or configure Windows Defender Firewall
```

#### **Linux**
```bash
# Add user to wireshark group for packet capture
sudo usermod -a -G wireshark $USER

# or use sudo for network operations
sudo python guardian_engine.py
```

#### **macOS**
```bash
# Install Xcode command line tools
xcode-select --install

# Grant network permissions in System Preferences
# Security & Privacy > Privacy > Full Disk Access
```

---

## 🧪 Installation Verification

### **Basic Test**

```python
# test_installation.py
import sys
sys.path.append('src')
sys.path.append('semantic_substrate_engine_v2/src')

try:
    from guardian_engine import GuardianCybersecurityEngine
    from baseline_biblical_substrate import BiblicalSemanticSubstrate
    
    # Test semantic engine
    semantic = BiblicalSemanticSubstrate()
    coords = semantic.analyze_concept("network security wisdom", "test")
    
    # Test guardian engine
    guardian = GuardianCybersecurityEngine()
    guardian.initialize_security_database()
    
    print("✅ Installation successful!")
    print(f"   Semantic Engine: {coords.divine_resonance():.3f} divine resonance")
    print(f"   Guardian Engine: {len(guardian.threat_log)} initial threats")
    
except Exception as e:
    print(f"❌ Installation failed: {e}")
    sys.exit(1)
```

### **Comprehensive Test**

```bash
# Run all tests
python -m pytest tests/ -v

# Run specific test categories
python -m pytest tests/test_guardian_engine.py -v
python -m pytest semantic_substrate_engine_v2/tests/test_all.py -v

# Performance test
python examples/performance_test.py
```

---

## 🌐 Network Interface Setup

### **Identify Network Interfaces**

```python
# list_interfaces.py
import psutil
import socket

def get_network_interfaces():
    """List available network interfaces"""
    interfaces = psutil.net_if_addrs()
    
    print("Available Network Interfaces:")
    for name, addresses in interfaces.items():
        print(f"\n{name}:")
        for addr in addresses:
            if addr.family == socket.AF_INET:
                print(f"  IPv4: {addr.address}")
            elif addr.family == socket.AF_INET6:
                print(f"  IPv6: {addr.address}")

if __name__ == "__main__":
    get_network_interfaces()
```

### **Configure Monitoring**

```python
# configuration.py
NETWORK_CONFIG = {
    'monitoring_interface': 'eth0',  # Change based on your system
    'buffer_size': 1000,
    'analysis_interval': 0.1,
    'log_level': 'INFO'
}

BIBLICAL_CONFIG = {
    'divine_resonance_threshold': 0.15,
    'minimum_biblical_balance': 0.05,
    'enable_scriptural_responses': True
}
```

---

## 🚨 Troubleshooting

### **Common Issues**

#### **Import Errors**
```bash
# Issue: ModuleNotFoundError
# Solution: Check Python path and virtual environment

# Verify paths
python -c "import sys; print('\n'.join(sys.path))"

# Reinstall in virtual environment
pip uninstall guardian-cybersecurity
pip install -e .
```

#### **Permission Errors**
```bash
# Issue: Permission denied for packet capture
# Solution: Run with appropriate privileges

# Linux/macOS
sudo python guardian_engine.py

# Windows (Run as Administrator)
# or configure capabilities
```

#### **Dependency Conflicts**
```bash
# Issue: Version conflicts
# Solution: Use virtual environment

python -m venv clean_env
source clean_env/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

#### **Unicode Issues**
```bash
# Issue: Unicode encoding errors on Windows
# Solution: Set environment variable

# Windows Command Prompt
set PYTHONIOENCODING=utf-8

# PowerShell
$env:PYTHONIOENCODING="utf-8"

# Linux/macOS
export PYTHONIOENCODING=utf-8
```

### **Performance Issues**

#### **High CPU Usage**
```python
# Reduce monitoring frequency
ANALYSIS_INTERVAL = 0.5  # Increase from 0.1
BUFFER_SIZE = 500         # Reduce from 1000
```

#### **Memory Usage**
```python
# Enable garbage collection
import gc
gc.collect()  # Call periodically
```

---

## 🐳 Docker Deployment

### **Dockerfile**

```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    libpcap-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Run tests
RUN python -m pytest tests/ -v

# Expose ports
EXPOSE 8080 8090

# Run application
CMD ["python", "guardian_engine.py"]
```

### **docker-compose.yml**

```yaml
version: '3.8'

services:
  guardian:
    build: .
    container_name: guardian-cybersecurity
    network_mode: host  # For packet capture
    volumes:
      - ./logs:/app/logs
      - ./config:/app/config
    environment:
      - PYTHONIOENCODING=utf-8
    restart: unless-stopped
    
  dashboard:
    build: .
    container_name: guardian-dashboard
    ports:
      - "8090:8090"
    volumes:
      - ./logs:/app/logs
    environment:
      - DASHBOARD_MODE=true
    command: ["python", "dashboard.py"]
```

---

## 📚 Next Steps

### **1. Run Quick Test**
```bash
python quick_test_windows.py  # Windows
python quick_test.py          # Other platforms
```

### **2. Explore Examples**
```bash
python examples/network_protection.py
python examples/threat_analysis.py
```

### **3. Read Documentation**
- [API Reference](docs/API_REFERENCE.md)
- [Biblical Principles](docs/BIBLICAL_SECURITY_PRINCIPLES.md)
- [Configuration Guide](docs/CONFIGURATION.md)

### **4. Join Community**
- [GitHub Discussions](https://github.com/your-username/guardian-cybersecurity-engine/discussions)
- [Report Issues](https://github.com/your-username/guardian-cybersecurity-engine/issues)

---

## 🆘 Get Help

If you encounter issues:

1. **Check the logs** in `logs/guardian.log`
2. **Run diagnostics**: `python diagnostics.py`
3. **Search existing issues** on GitHub
4. **Create new issue** with detailed information
5. **Join our community** for real-time help

---

> *"If any of you lacks wisdom, you should ask God, who gives generously to all without finding fault, and it will be given to you."* - James 1:5

---

**Installation Complete!** 🎉 Your Guardian Cybersecurity Engine is ready to protect your network with biblical wisdom. 🛡️📖