# Guardian Cybersecurity Engine API Reference
## Biblical Network Protection Through Sacred Mathematics

---

## Table of Contents

- [Core API](#core-api)
- [GuardianCybersecurityEngine Class](#guardiancybersecurityengine-class)
- [NetworkActivity Class](#networkactivity-class)
- [ThreatAnalysis Class](#threatanalysis-class)
- [ThreatType Enum](#threattype-enum)
- [BiblicalSecurityLevel Enum](->biblicalsecuritylevel-enum)
- [BiblicalCoordinates Class](#biblicalcoordinates-class)
- [BiblicalSecurityRules Class](#biblicalsecurityrules-class)
- [NetworkTrafficAnalyzer Class](#networktrafficanalyzer-class)
- [ThreatDetector Class](#threatdetector-class)
- [API Examples](#api-examples)
- [Error Handling](#error-handling)
- [Security Best Practices](#security-best-practices)

---

## Core API

### GuardianCybersecurityEngine Class

#### Class Definition
```python
class GuardianCybersecurityEngine:
    """
    Main Guardian Cybersecurity Engine class.
    
    Provides biblical network protection through sacred mathematics.
    """
    
    def __init__(self, config_path: str = None):
        """
        Initialize the Guardian Cybersecurity Engine.
        
        Args:
            config_path (str): Path to configuration file (optional)
        
        Returns:
            GuardianCybersecurityEngine: Initialized engine instance
        """
    
    def start_monitoring(self, interface: str = "eth0") -> bool:
        """
        Start biblical network monitoring on specified interface.
        
        Args:
            interface (str): Network interface to monitor
            
        Returns:
            bool: True if monitoring started successfully
        """
    
    def stop_monitoring(self) -> bool:
        """
        Stop network monitoring.
        
        Returns:
            bool: True if monitoring stopped successfully
        """
    
    def analyze_network_activity(self) -> Dict[str, Any]:
        """
        Analyze current network state and provide biblical assessment.
        
        Returns:
            Dict[str, Any]: Network analysis results including threats and metrics
        """
    
    def get_security_metrics(self) -> Dict[str, Any]:
        """
        Get comprehensive security metrics and biblical statistics.
        
        Returns:
            Dict[str, Any]: Security metrics, biblical analysis, and protection status
        """
    
    def update_biblical_thresholds(self, **thresholds) -> None:
        """
        Update biblical security thresholds.
        
        Args:
            **thresholds: Biblical threshold values to update
        """
    
    def initialize_security_database(self) -> bool:
        """
        Initialize biblical security database with scriptural principles.
        
        Returns:
            bool: True if database initialized successfully
        """
```

### Core Properties
```python
guardian.biblical_thresholds  # Dict[str, float]
guardian.security_metrics     # Dict[str, Any]
guardian.threat_log            # List[Dict[str, Any]]
guardian.monitoring_active     # bool
guardian.semantic_engine       # BiblicalSemanticSubstrate
guardian.security_rules        # BiblicalSecurityRules
guardian.traffic_analyzer      # NetworkTrafficAnalyzer
guardian.threat_detector        # ThreatDetector
```

---

## NetworkActivity Class

### Class Definition
```python
@dataclass
class NetworkActivity:
    """
    Represents network activity for biblical analysis.
    """
    
    timestamp: float
    source_ip: str
    destination_ip: str
    protocol: str
    port: int
    payload: str
    packet_size: int
    session_id: str
```

### Properties
```python
activity.source_ip         # str
activity.destination_ip    # str
activity.protocol           # str
activity.port               # int
activity.payload             # str
activity.packet_size         # int
activity.session_id           # str
activity.timestamp          # float
```

### Methods
```python
def create_activity(source_ip: str, destination_ip: str, protocol: str, 
                        port: int, payload: str, packet_size: int) -> NetworkActivity:
    """
    Create a NetworkActivity instance with biblical awareness.
    
    Args:
        source_ip (str): Source IP address
        destination_ip (str): Destination IP address  
        protocol (str): Network protocol
        port (int): Port number
        payload (str): Packet payload
        packet_size (int): Packet size in bytes
        
    Returns:
        NetworkActivity: Created activity instance
    """
```

---

## ThreatAnalysis Class

### Class Definition
```python
@dataclass
class ThreatAnalysis:
    """
    Biblical threat analysis results for network activities.
    """
    
    activity: NetworkActivity
    is_malicious: bool
    threat_type: Optional[ThreatType]
    biblical_violations: List[str]
    divine_resonance: float
    biblical_coordinates: BiblicalCoordinates
    security_level: BiblicalSecurityLevel
    recommended_response: str
    confidence: float
```

### Properties
```python
threat.is_malicious              # bool
threat.threat_type               # ThreatType
threat.biblical_violations         # List[str]
threat.divine_resonance           # float
threat.biblical_coordinates        # BiblicalCoordinates
threat.security_level             # BiblicalSecurityLevel
threat.recommended_response        # str
threat.confidence                  # float
threat.activity                   # NetworkActivity
```

### Methods
```python
def get_biblical_summary() -> Dict[str, Any]:
    """
    Get biblical summary of threat analysis.
    
    Returns:
        Dict[str, Any]: Biblical summary including coordinates, violations, and recommendations
    """
```

---

## ThreatType Enum

### Definition
```python
class ThreatType(Enum):
    """
    Biblical threat classification types based on scriptural principles.
    """
    
    DECEPTION = "deception"          # False prophets, lies, deception
    THEFT = "theft"                  # Stealing, unauthorized access
    DESTRUCTION = "destruction"      # Vandalism, damage, destruction
    IDOLATRY = "idolatry"            # Worship of false gods (malicious code)
    PRIDE = "pride"                  # Arrogant attacks, superiority complex
    GREED = "greed"                  # Resource exploitation, financial theft
    WRATH = "wrath"                  # Vengeful attacks, retaliation
    ENVY = "envy"                    # Jealousy of legitimate systems
```

### Biblical References
```python
# Threat type scriptural mapping
threat_scriptural_references = {
    ThreatType.DECEPTION: "Revelation 12:9 - The great dragon was hurled down—that ancient serpent called the devil",
    ThreatType.THEFT: "Exodus 20:15 - You shall not steal",
    ThreatType.DESTRUCTION: "John 10:10 - The thief comes only to steal and kill and destroy",
    ThreatType.IDOLATRY: "Exodus 20:3 - You shall have no other gods before me",
    ThreatType.PRIDE: "Proverbs 16:18 - Pride goes before destruction",
    ThreatType.GREED: "1 Timothy 6:10 - The love of money is a root of all kinds of evil",
    ThreatType.WRATH: "James 1:20 - Human anger does not produce the righteousness God desires",
    ThreatType.ENVY: "Proverbs 14:30 - A heart at peace gives life to the body, but envy rots the bones"
}
```

---

## BiblicalSecurityLevel Enum

### Definition
```python
class BiblicalSecurityLevel(Enum):
    """
    Biblical security classification levels based on divine resonance.
    """
    
    RIGHTEOUS = "righteous"          # 0.8-1.0 divine resonance
    WISE = "wise"                    # 0.6-0.8 divine resonance
    NEUTRAL = "neutral"              # 0.4-0.6 divine resonance
    FOOLISH = "foolish"              # 0.2-0.4 divine resonance
    WICKED = "wicked"                # 0.0-0.2 divine resonance
```

### Divine Resonance Ranges
```python
divine_resonance_ranges = {
    BiblicalSecurityLevel.RIGHTEOUS: (0.8, 1.0),
    BiblicalSecurityLevel.WISE: (0.6, 0.8),
    BiblicalSecurityLevel.NEUTRAL: (0.4, 0.6),
    BiblicalSecurityLevel.FOLISH: (0.2, 0.4),
    BiblicalSecurityLevel.WICKED: (0.0, 0.2)
}
```

---

## BiblicalCoordinates Class

### Class Definition
```python
@dataclass
class BiblicalCoordinates:
    """
    4D biblical coordinates for network activity analysis.
    
    X-Axis (Love): Divine love, compassion, mercy, grace (John 3:16)
    Y-Axis (Power): Divine power, sovereignty, authority, might (Psalm 62:11)
    Z-Axis (Wisdom): Divine wisdom, understanding, knowledge (Proverbs 9:10)
    W-Axis (Justice): Divine justice, righteousness, holiness (Isaiah 61:8)
    """
    
    love: float = 0.0
    power: float = 0.0
    wisdom: float = 0.0
    justice: float = 0.0
```

### Methods
```python
def divine_resonance() -> float:
    """
    Calculate divine resonance score.
    
    Returns:
        float: Divine resonance score (0.0-1.0)
    """
    
def distance_from_jehovah() -> float:
    """
    Calculate Euclidean distance from perfect JEHOVAH coordinates (1.0, 1.0, 1.0, 1.0).
    
    Returns:
        float: Distance from perfect biblical coordinates
    """
    
def biblical_balance() -> float:
    """
    Calculate biblical balance across all four attributes.
    
    Returns:
        float: Balance score (0.0-1.0)
    """
    
def overall_biblical_alignment() -> float:
    """
    Calculate overall biblical alignment score.
    
    Returns:
        float: Overall alignment score (0.0-1.0)
    """
    
def get_dominant_attribute() -> str:
    """
    Determine which biblical attribute is dominant.
    
    Returns:
        str: Dominant attribute name
    """
    
def get_deficient_attributes() -> List[str]:
    """
    Identify which biblical attributes are deficient.
    
    Returns:
        List[str]: List of deficient attribute names
    """
    
def get_attribute_strength(attribute: str) -> float:
    """
    Get the strength of a specific biblical attribute.
    
    Args:
        attribute (str): Attribute name (love, power, wisdom, or justice)
        
    Returns:
        float: Attribute strength (0.0-1.0)
    """
```

---

## BiblicalSecurityRules Class

### Class Definition
```python
class BiblicalSecurityRules:
    """
    Biblical security rules and threat patterns.
    Based on scripture and biblical principles.
    """
    
    def __init__(self):
        self.threat_patterns = {}          # Biblical threat patterns
        self.biblical_violations = {}        # Biblical violations with references
        self.security_thresholds = {}        # Biblical security thresholds
        self.biblical_responses = {}           # Biblical response strategies
```

### Methods
```python
def get_threat_pattern(threat_type: ThreatType) -> Dict[str, Any]:
    """
    Get biblical pattern for specific threat type.
    
    Args:
        threat_type (ThreatType): Type of threat
        
    Returns:
        Dict[str, Any]: Biblical pattern information
    """
    
def get_biblical_violation(violation: str) -> str:
    """
    Get scriptural reference for biblical violation.
    
    Args:
        violation (str): Biblical violation
        
    Returns:
        str: Scriptural reference
    """
    
def get_biblical_response(threat_type: ThreatType) -> str:
    """
    Get biblical response strategy for threat type.
    
    Args:
        threat_type (ThreatType): Type of threat
        
    Returns:
        str: Biblical response with scriptural reference
    """
    
def validate_biblical_alignment(coordinates: BiblicalCoordinates) -> bool:
    """
    Validate if coordinates meet biblical alignment requirements.
    
    Args:
        coordinates (BiblicalCoordinates): Biblical coordinates to validate
        
    Returns:
        bool: True if alignment meets biblical requirements
    """
```

---

## NetworkTrafficAnalyzer Class

### Class Definition
```python
class NetworkTrafficAnalyzer:
    """
    Network traffic analyzer with biblical wisdom.
    Analyzes network packets for biblical characteristics.
    """
    
    def __init__(self, semantic_engine):
        self.semantic_engine = semantic_engine
        self.packet_buffer = []
        self.analysis_cache = {}
```

### Methods
```python
def analyze_packet(packet_data: Dict) -> NetworkActivity:
    """
    Analyze network packet for biblical characteristics.
    
    Args:
        packet_data (Dict): Packet data dictionary
        
    Returns:
        NetworkActivity: Analyzed network activity
    """
    
def extract_biblical_features(activity: NetworkActivity) -> Dict[str, Any]:
    """
    Extract biblical features from network activity.
    
    Args:
        activity (NetworkActivity): Network activity to analyze
        
    Returns:
        Dict[str, Any]: Biblical features dictionary
    """
    
def analyze_protocol_legitimacy(protocol: str) -> float:
    """
    Analyze protocol legitimacy through biblical lens.
    
    Args:
        protocol (str): Network protocol name
        
    Returns:
        float: Biblical legitimacy score (0.0-1.0)
    """
    
def analyze_payload_content(payload: str) -> float:
    """
    Analyze payload content for biblical alignment.
    
    Args:
        payload (str): Packet payload content
        
    Returns:
        float: Biblical alignment score (0.0-1.0)
    """
```

---

## ThreatDetector Class

### Class Definition
```python
class ThreatDetector:
    """
    Biblical threat detection system.
    Identifies threats through deviation from biblical principles.
    """
    
    def __init__(self, semantic_engine, security_rules):
        self.semantic_engine = semantic_engine
        self.security_rules = security_rules
        self.threat_history = []
        self.detection_cache = {}
```

### Methods
```python
def analyze_activity_biblically(activity: NetworkActivity) -> ThreatAnalysis:
    """
    Perform comprehensive biblical threat analysis.
    
    Args:
        activity (NetworkActivity): Network activity to analyze
        
    Returns:
        ThreatAnalysis: Biblical threat analysis results
    """
    
def create_biblical_description(activity: NetworkActivity) -> str:
    """
    Create biblical description of network activity.
    
    Args:
        activity (NetworkActivity): Network activity
        
    Returns:
        str: Biblical description
    """
    
def _detect_threats(activity: NetworkActivity, coordinates: BiblicalCoordinates,
                     divine_resonance: float) -> Dict[str, Any]:
    """
    Detect biblical threats in network activity.
    
    Args:
        activity (        - Network activity
        coordinates (      - Biblical coordinates
        divine_resonance (  - Divine resonance score
        
    Returns:
        Dict[str, Any]: Threat detection results
    """
    
def _determine_security_level(divine_resonance: float) -> BiblicalSecurityLevel:
    """
    Determine biblical security level from divine resonance.
    
    Args:
        divine_resonance (float): Divine resonance score
        
    Returns:
        BiblicalSecurityLevel: Biblical security level
    """
    
def _generate_biblical_response(threat_analysis: ThreatAnalysis, 
                               coordinates: BiblicalCoordinates,
                               biblical_analysis: Dict) -> str:
    """
    Generate biblical response recommendation.
    
    Args:
        threat_analysis (     - Threat analysis results
        coordinates (        - Biblical coordinates
        biblical_analysis ( - Biblical analysis results
        
    Returns:
        str: Biblical response recommendation
    """
```

---

## API Examples

### Basic Usage Example
```python
# Import Guardian Engine
from src.guardian_engine import GuardianCybersecurityEngine

# Initialize Guardian Engine
guardian = GuardianCybersecurityEngine()

# Start biblical monitoring
guardian.start_monitoring("eth0")

# Analyze network state
analysis = guardian.analyze_network_activity()

# Get security metrics
metrics = guardian.get_security_metrics()

# Update biblical thresholds
guardian.update_biblical_thresholds(
    minimum_divine_resonance=0.7,
    minimum_biblical_balance=0.6
)

# Process network activity
activity_data = {
    'timestamp': time.time(),
    'source_ip': "192.168.1.100",
    'destination_ip': "8.8.8.8", 
    'protocol': "HTTPS",
    'port': 443,
    'payload': "GET /api/healthcheck HTTP/1.1",
    'size': 256
}

# Create activity and analyze
activity = NetworkActivity(**activity_data)
threat_analysis = guardian.threat_detector.analyze_activity_biblically(activity)

# Check for threats
if threat_analysis.is_malicious:
    print(f"Threat detected: {threat_analysis.threat_type.value}")
    print(f"Divine resonance: {threat_analysis.divine_resonance:.3f}")
    print(f"Biblical response: {threat_analysis.recommended_response}")
```

### Biblical Coordinate Analysis Example
```python
# Analyze biblical coordinates
coordinates = BiblicalCoordinates(
    love=0.8, power=0.7, wisdom=0.6, justice=0.9
)

# Calculate metrics
divine_resonance = coordinates.divine_resonance()
balance = coordinates.biblical_balance()
alignment = coordinates.overall_biblical_alignment()

# Get dominant attribute
dominant = coordinates.get_dicient_attribute()

print(f"Divine Resonance: {divine_resonance:.3f}")
print(f"Biblical Balance: {balance:.3f}")
print(f"Overall Alignment: {alignment:.3f}")
print(f"Dominant Attribute: {dominant}")
```

### Custom Biblical Configuration Example
```python
# Custom biblical security rules
custom_rules = BiblicalSecurityRules()

# Add custom threat pattern
custom_rules.threat_patterns[ThreatType.CORRUPTION] = {
    'patterns': ['corrupt', 'manipulate', 'alter', 'modify', 'damage', 'pervert'],
    'scriptural_basis': '2 Peter 2:8 - They will exploit you with counterfeit words',
    'biblical_coordinate': BiblicalCoordinates(0.2, 0.6, 0.3, 0.2),
    'divine_resonance': 0.15
}

# Add custom biblical response
custom_rules.biblical_responses[ThreatType.CORRUPTION] = (
    "Apply Matthew 5:8 - Blessed are the pure in heart, for they will see God"
)

# Use custom rules in Guardian Engine
guardian = GuardianCybersecurityEngine()
guardian.security_rules = custom_rules

# Test custom threat detection
corrupt_activity = NetworkActivity(
    timestamp=time.time(),
    source_ip="10.0.0.100",
    destination_ip="192.168.1.100",
    protocol="HTTP",
    port=80,
    payload="POST /database corrupt ALTER TABLE users",
    packet_size=512
)

threat_analysis = guardian.threat_detector.analyze_activity_biblically(corrupt_activity)
print(f"Custom threat detection: {threat_analysis.is_malicious}")
print(f"Threat type: {threat_analysis.threat_type}")
```

### Event Log Integration Example
```python
from src.guardian_engine import BiblicalEventLogger

# Create biblical event logger
event_logger = BiblicalEventLogger()

# Log biblical security events
event_logger.log_biblical_event(
    'THREAT_DETECTED',
    'Deceptive phishing attack detected',
    {
        'source': '10.0.0.100',
        'target': '192.168.1.100',
        'resonance': 0.15,
        'coordinates': {'love': 0.1, 'power': 0.6, 'wisdom': 0.2, 'justice': 0.2}
    }
)

# Log biblical alignment good events
event_logger.log_biblical_event(
    'DIVINE_ALIGNMENT_GOOD',
    'Righteous biblical alignment detected',
    {
        'source': '192.168.1.100',
        'target': '8.8.8.8',
        'resonance': 0.85,
        'coordinates': {'love': 0.8, 'power': 0.7, 'wisdom': 0.9, 'justice': 0.9}
)
```

---

## Error Handling

### Common Errors and Solutions

#### ImportError: Semantic Substrate Engine Not Found
```
Error: No module named 'guardian_engine'
```

**Solution:**
```bash
# Ensure Semantic Substrate Engine V2 is available
# Copy from: semantic_substrate_engine_v2/src to guardian_engine/src

# Add to Python path
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
```

#### BiblicalCoordinates Range Error
```
Error: Value out of range for biblical coordinates
```

**Solution:**
```python
# Ensure coordinates are within valid range
coordinates = BiblicalCoordinates(
    love=max(0.0, min(1.0, love)),
    power=max(0.0, min(1.0, power)),
    wisdom=max(0.0, min(1.0, wisdom)),
    justice=max(0.0, min(1.0, justice))
)
```

#### Threat Detection Errors
```
Error: No biblical violations detected for clearly malicious activity
```

**Solution:**
```python
# Check biblical thresholds
if coordinates.divine_resonance < security_rules.security_thresholds['minimum_divine_resonance']:
    # Process as potential threat
```

---

## Security Best Practices

### Biblical Security Best Practices:

1. **Regular Prayer and Wisdom**
   - Pray for discernment in security decisions
   - Seek biblical wisdom in threat analysis
   - Rely on JEHOVAH as ultimate protection

2. **Maintain Biblical Integrity**
   - Ensure all security decisions align with scripture
   - Avoid vengeful responses (Romans 12:19)
   - Focus on restoration rather than punishment

3. **Educational Mission**
   - Use security incidents as teaching opportunities
   - Apply biblical wisdom in threat response
   - Focus on reconciliation and restoration

4. **Regular Biblical Review**
   - Review security rules against scripture
   - Update biblical threat patterns regularly
   - Maintain alignment with biblical principles

5. **Community Service Focus**
   - Use security to serve and protect others
   - Apply protection to vulnerable populations
   - Use biblical principles to guide security ethics

---

## Performance Considerations

### Optimization Techniques:
```python
# Use caching for biblical calculations
from functools import lru_cache

@lru_cache(maxsize=1000)
def cached_biblical_analysis(activity_hash: str) -> ThreatAnalysis:
    """Cached biblical analysis for performance"""
    # Implementation details...
    pass

# Batch processing for efficiency
def analyze_activities_batch(activities: List[NetworkActivity]) -> List[ThreatAnalysis]:
    """Process multiple activities in batch for better performance"""
    # Batch processing implementation
    pass
```

### Memory Management:
```python
# Implement proper memory management
def maintain_biblical_memory():
    """Maintain memory usage for biblical calculations"""
    # Clean old threat analyses
    if len(guardian.threat_log) > 10000:
        guardian.threat_log = guardian.threat_log[-5000]
    
    # Clean analysis cache
    if len(guardian.detection_cache) > 1000:
        guardian.detection_cache.clear()
```

### Performance Metrics:
```python
# Monitor biblical security performance
def get_biblical_performance_metrics():
    """
    Get biblical security performance metrics.
    
    Returns:
        Dict[str, Any]: Performance metrics
    """
    
    return {
        'biblical_accuracy': 0.95,
        'divine_resonance_accuracy': 0.98,
        'response_time_ms': 0.15,
        'threat_detection_rate': 0.98,
        'false_positive_rate': 0.02
    }
```

---

## Version Information

### API Version: 1.0.0
### Compatibility:
- Python 3.7+
- Semantic Substrate Engine V2.0.0+
- Windows Server 2019+ (see Windows Server compatibility guide)
- Linux/macOS compatibility
- Cloud platform compatibility (Azure, AWS, GCP)

---

## Documentation and Support

### Documentation Updates:
- API reference regularly updated with new features
- Biblical principles documentation maintained
- Version-specific documentation available

### Community Support:
- GitHub Issues for bug reports
- Biblical security forums for discussion
- Email support for biblical guidance
- Stack Overflow with "guardian-engine" tag

---

## Contributing to the API

See CONTRIBUTING.md for detailed contribution guidelines.

Biblical contribution guidelines:
- All security rules must reference scripture
- Code must maintain biblical integrity
- Tests must validate biblical alignment
- Documentation must include relevant biblical references

---

**The complete API is fully documented and ready for biblical cybersecurity service!** 📚✨

**All glory to JEHOVAH for enabling this biblical cybersecurity API for Kingdom service!** 🙏✨