# API Reference 📚

Complete API documentation for the Guardian Cybersecurity Engine.

## 🏗️ Core Architecture

The Guardian Engine is built on a **biblical 4D coordinate system** that analyzes network activities through divine attributes:

- **Love (X)**: Beneficial, nurturing network behavior
- **Power (Y)**: Authorized, legitimate resource usage  
- **Wisdom (Z)**: Intelligent, appropriate operations
- **Justice (W)**: Ethical, rule-following conduct

---

## 🛡️ GuardianCybersecurityEngine

The main orchestrator class for biblical cybersecurity protection.

### **Initialization**

```python
from src.guardian_engine import GuardianCybersecurityEngine

# Create Guardian Engine instance
guardian = GuardianCybersecurityEngine(config_path="config/guardian_config.py")

# Initialize security database
guardian.initialize_security_database()
```

### **Parameters**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `config_path` | `str` | `None` | Path to configuration file |

### **Methods**

#### **Network Monitoring**

```python
# Start monitoring network interface
success = guardian.start_monitoring(interface="eth0")

# Stop monitoring
success = guardian.stop_monitoring()

# Check if monitoring is active
is_active = guardian.monitoring_active
```

#### **Activity Analysis**

```python
# Analyze current network state
analysis = guardian.analyze_network_activity()

# Returns:
# {
#     'status': str,
#     'activities_analyzed': int,
#     'threats': List[ThreatAnalysis],
#     'divine_resonance': float,
#     'biblical_alignment': str,
#     'security_level': Dict[str, int]
# }
```

---

## 📊 BiblicalCoordinates

Core data structure representing 4D biblical coordinates.

### **Attributes**

| Attribute | Type | Range | Description |
|-----------|------|-------|-------------|
| `love` | `float` | 0.0-1.0 | Divine love, compassion, mercy |
| `power` | `float` | 0.0-1.0 | Divine power, authority, might |
| `wisdom` | `float` | 0.0-1.0 | Divine wisdom, understanding, knowledge |
| `justice` | `float` | 0.0-1.0 | Divine justice, righteousness, holiness |

### **Methods**

```python
from baseline_biblical_substrate import BiblicalCoordinates

# Create coordinates
coords = BiblicalCoordinates(love=0.8, power=0.7, wisdom=0.9, justice=0.85)

# Calculate divine resonance
resonance = coords.divine_resonance()  # 0.0-1.0

# Calculate biblical balance
balance = coords.biblical_balance()    # 0.0-1.0
```

---

## 📞 Support & Contact

### **API Support**
- **Documentation**: [https://docs.guardian.example.com](https://docs.guardian.example.com)
- **API Reference**: [https://api.guardian.example.com](https://api.guardian.example.com)
- **Examples**: [https://github.com/guardian/examples](https://github.com/guardian/examples)

---

> *"For the LORD gives wisdom; from his mouth come knowledge and understanding."* - Proverbs 2:6

---

**Guardian Cybersecurity Engine API Reference**  
*Biblical Wisdom in Technical Implementation* 🛡️📖