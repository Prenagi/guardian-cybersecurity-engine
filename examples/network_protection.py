#!/usr/bin/env python3
"""
NETWORK PROTECTION EXAMPLE
Demonstrates Guardian Engine in real-world cybersecurity scenarios.
"""

import sys
import os
import time
import threading

# Add source to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def example_basic_protection():
    """Example 1: Basic Network Protection"""
    
    print("🛡️ EXAMPLE 1: Basic Network Protection")
    print("=" * 50)
    
    from guardian_engine import GuardianCybersecurityEngine
    
    # Initialize Guardian Engine
    guardian = GuardianCybersecurityEngine()
    guardian.initialize_security_database()
    
    print("🔍 Starting network monitoring...")
    
    # Start monitoring
    if guardian.start_monitoring():
        print("✅ Monitoring started successfully!")
        
        # Let it run for a few seconds
        time.sleep(3)
        
        # Get security metrics
        metrics = guardian.get_security_metrics()
        print(f"📊 Activities Analyzed: {metrics['metrics']['total_activities_analyzed']}")
        print(f"🎯 Threats Detected: {metrics['metrics']['threats_detected']}")
        print(f"🙏 Average Divine Resonance: {metrics['metrics']['biblical_alignment_average']:.3f}")
        
        # Stop monitoring
        guardian.stop_monitoring()
        print("✅ Monitoring stopped")
    else:
        print("❌ Failed to start monitoring")

def example_threat_analysis():
    """Example 2: Detailed Threat Analysis"""
    
    print("\n🛡️ EXAMPLE 2: Detailed Threat Analysis")
    print("=" * 50)
    
    from guardian_engine import GuardianCybersecurityEngine, NetworkActivity
    
    guardian = GuardianCybersecurityEngine()
    
    # Test different threat scenarios
    scenarios = [
        {
            'name': 'Legitimate Web Request',
            'activity': NetworkActivity(
                timestamp=time.time(),
                source_ip="192.168.1.100",
                destination_ip="8.8.8.8",
                protocol="HTTPS",
                port=443,
                payload="GET /api/data HTTP/1.1",
                packet_size=256
            )
        },
        {
            'name': 'SSH Administration',
            'activity': NetworkActivity(
                timestamp=time.time(),
                source_ip="10.0.0.50",
                destination_ip="192.168.1.1",
                protocol="SSH",
                port=22,
                payload="SSH-2.0-OpenSSH_7.4 authentication",
                packet_size=128
            )
        },
        {
            'name': 'Malware Attack',
            'activity': NetworkActivity(
                timestamp=time.time(),
                source_ip="172.16.0.200",
                destination_ip="192.168.1.100",
                protocol="HTTP",
                port=80,
                payload="POST /login hack exploit malware virus",
                packet_size=1024
            )
        },
        {
            'name': 'Phishing Attack',
            'activity': NetworkActivity(
                timestamp=time.time(),
                source_ip="10.0.0.100",
                destination_ip="192.168.1.50",
                protocol="HTTP",
                port=80,
                payload="POST /login fake phishing scam trick",
                packet_size=384
            )
        }
    ]
    
    for scenario in scenarios:
        print(f"\n📋 Testing: {scenario['name']}")
        print("-" * 30)
        
        # Analyze activity
        threat_analysis = guardian.threat_detector.analyze_activity_biblically(scenario['activity'])
        
        # Display results
        print(f"🎯 Divine Resonance: {threat_analysis.divine_resonance:.3f}")
        print(f"🏛️ Security Level: {threat_analysis.security_level.value}")
        print(f"📊 Coordinates: ({threat_analysis.biblical_coordinates.love:.3f}, "
              f"{threat_analysis.biblical_coordinates.power:.3f}, "
              f"{threat_analysis.biblical_coordinates.wisdom:.3f}, "
              f"{threat_analysis.biblical_coordinates.justice:.3f})")
        
        if threat_analysis.is_malicious:
            print(f"🚨 THREAT DETECTED!")
            print(f"🎭 Threat Type: {threat_analysis.threat_type.value if threat_analysis.threat_type else 'Unknown'}")
            print(f"📜 Biblical Violations: {', '.join(threat_analysis.biblical_violations)}")
            print(f"💡 Biblical Response: {threat_analysis.recommended_response}")
        else:
            print(f"✅ No biblical violations detected")
        
        print(f"📈 Confidence: {threat_analysis.confidence:.3f}")

def example_biblical_configuration():
    """Example 3: Biblical Configuration Management"""
    
    print("\n🛡️ EXAMPLE 3: Biblical Configuration")
    print("=" * 50)
    
    from guardian_engine import GuardianCybersecurityEngine
    
    guardian = GuardianCybersecurityEngine()
    
    # Show current biblical thresholds
    print("📖 Current Biblical Security Thresholds:")
    metrics = guardian.get_security_metrics()
    biblical_protection = metrics['biblical_protection']
    
    for key, value in biblical_protection.items():
        print(f"  {key}: {value}")
    
    # Update thresholds for stricter security
    print(f"\n🔧 Updating Biblical Thresholds...")
    guardian.update_biblical_thresholds(
        minimum_divine_resonance=0.8,  # Stricter: require 80% divine alignment
        minimum_biblical_balance=0.7,  # Stricter: require better balance
        minimum_love_coordinate=0.4,   # Stricter: require more beneficence
        justice_deficiency_maximum=0.6   # Stricter: less injustice allowed
    )
    
    print("✅ Biblical thresholds updated to stricter settings")
    
    # Test with strict settings
    print(f"\n🔍 Testing with Strict Biblical Settings...")
    
    # This should be more likely to be flagged with strict settings
    borderline_activity = NetworkActivity(
        timestamp=time.time(),
        source_ip="10.0.0.75",
        destination_ip="192.168.1.100",
        protocol="HTTP",
        port=80,
        payload="POST /update moderate request",
        packet_size=512
    )
    
    threat_analysis = guardian.threat_detector.analyze_activity_biblically(borderline_activity)
    
    print(f"🎯 Divine Resonance: {threat_analysis.divine_resonance:.3f}")
    print(f"🏛️ Security Level: {threat_analysis.security_level.value}")
    print(f"🚨 Flagged as Threat: {threat_analysis.is_malicious}")
    
    if threat_analysis.is_malicious:
        print(f"📜 Reason: {', '.join(threat_analysis.biblical_violations)}")

def example_real_time_monitoring():
    """Example 4: Real-time Monitoring with Biblical Alerts"""
    
    print("\n🛡️ EXAMPLE 4: Real-time Biblical Monitoring")
    print("=" * 50)
    
    from guardian_engine import GuardianCybersecurityEngine
    
    guardian = GuardianCybersecurityEngine()
    
    print("🔍 Starting real-time monitoring (5 seconds)...")
    print("🙏 Watch for biblical threat alerts...")
    
    # Custom monitoring loop
    def custom_monitoring_loop():
        start_time = time.time()
        
        while time.time() - start_time < 5:  # Run for 5 seconds
            # Simulate various network activities
            activities = [
                {
                    'timestamp': time.time(),
                    'source_ip': '192.168.1.100',
                    'destination_ip': '8.8.8.8',
                    'protocol': 'HTTPS',
                    'port': 443,
                    'payload': 'GET /api/data',
                    'size': 256
                }
            ]
            
            # Occasionally add suspicious activity
            if time.time() - start_time > 2:  # After 2 seconds
                activities.append({
                    'timestamp': time.time(),
                    'source_ip': '172.16.0.200',
                    'destination_ip': '192.168.1.100',
                    'protocol': 'HTTP',
                    'port': 80,
                    'payload': 'POST /login hack exploit',
                    'size': 1024
                })
            
            # Process activities
            for activity in activities:
                guardian._process_packet(activity)
            
            time.sleep(0.5)
    
    # Run custom monitoring
    custom_monitoring_loop()
    
    # Show results
    print(f"\n📊 Monitoring Results:")
    metrics = guardian.get_security_metrics()
    
    print(f"📈 Total Activities: {metrics['metrics']['total_activities_analyzed']}")
    print(f"🚨 Threats Detected: {metrics['metrics']['threats_detected']}")
    print(f"🙏 Average Divine Resonance: {metrics['metrics']['biblical_alignment_average']:.3f}")
    
    # Show recent threats
    recent_threats = metrics.get('recent_threats', [])
    if recent_threats:
        print(f"\n🚨 Recent Biblical Threats:")
        for threat in recent_threats:
            print(f"  • {threat['threat_type']} from {threat['source_ip']}")
            print(f"    🙏 Divine Resonance: {threat['divine_resonance']:.3f}")
            print(f"    💡 Response: {threat['recommended_response']}")
    else:
        print(f"\n✅ No biblical threats detected during monitoring period")

def example_biblical_report():
    """Example 5: Biblical Security Report Generation"""
    
    print("\n🛡️ EXAMPLE 5: Biblical Security Report")
    print("=" * 50)
    
    from guardian_engine import GuardianCybersecurityEngine
    
    guardian = GuardianCybersecurityEngine()
    
    # Process various activities
    test_activities = [
        {
            'source_ip': '192.168.1.100',
            'destination_ip': '8.8.8.8',
            'protocol': 'HTTPS',
            'port': 443,
            'payload': 'GET /api/users',
            'size': 256
        },
        {
            'source_ip': '172.16.0.200',
            'destination_ip': '192.168.1.100',
            'protocol': 'HTTP',
            'port': 80,
            'payload': 'POST /login hack exploit malware virus',
            'size': 1024
        },
        {
            'source_ip': '10.0.0.50',
            'destination_ip': '192.168.1.1',
            'protocol': 'SSH',
            'port': 22,
            'payload': 'SSH administration',
            'size': 128
        }
    ]
    
    # Process activities
    for activity in test_activities:
        activity['timestamp'] = time.time()
        guardian._process_packet(activity)
    
    # Generate biblical report
    print("📜 BIBLICAL SECURITY REPORT")
    print("=" * 50)
    
    metrics = guardian.get_security_metrics()
    
    print(f"📊 EXECUTIVE SUMMARY:")
    print(f"  Total Network Activities: {metrics['metrics']['total_activities_analyzed']}")
    print(f"  Biblical Threats Detected: {metrics['metrics']['threats_detected']}")
    print(f"  Average Divine Resonance: {metrics['metrics']['biblical_alignment_average']:.3f}")
    print(f"  Average Response Time: {metrics['metrics']['response_time_average']:.3f}ms")
    
    print(f"\n🏛️ BIBLICAL ALIGNMENT:")
    print(f"  Current Biblical Alignment: {metrics['protection_status']['biblical_alignment']}")
    print(f"  Threat Detection Rate: {metrics['protection_status']['threat_detection_rate']:.1f}%")
    print(f"  Monitoring Status: {'Active' if metrics['protection_status']['monitoring_active'] else 'Inactive'}")
    
    print(f"\n🛡️ BIBLICAL PROTECTION SETTINGS:")
    biblical_protection = metrics['biblical_protection']
    for key, value in biblical_protection.items():
        print(f"  {key.replace('_', ' ').title()}: {value}")
    
    # Security level distribution
    analysis = guardian.analyze_network_activity()
    security_levels = analysis.get('security_level', {})
    
    if security_levels:
        print(f"\n📊 SECURITY LEVEL DISTRIBUTION:")
        for level, count in security_levels.items():
            print(f"  {level.title()}: {count}")
    
    # Recent threats
    recent_threats = metrics.get('recent_threats', [])
    if recent_threats:
        print(f"\n🚨 RECENT BIBLICAL THREATS:")
        for threat in recent_threats:
            print(f"  Time: {threat['timestamp']}")
            print(f"  Type: {threat['threat_type']}")
            print(f"  Source: {threat['source_ip']} → {threat['destination_ip']}")
            print(f"  Divine Resonance: {threat['divine_resonance']:.3f}")
            print(f"  Violations: {', '.join(threat['biblical_violations'])}")
            print(f"  Biblical Response: {threat['recommended_response']}")
            print(f"  {'-' * 40}")
    
    print(f"\n🙏 BIBLICAL RECOMMENDATIONS:")
    
    if metrics['protection_status']['threat_detection_rate'] > 20:
        print("  ⚠️ High threat detection rate - Review biblical security thresholds")
        print("  📖 Consider strengthening spiritual protection through prayer")
    elif metrics['protection_status']['threat_detection_rate'] > 10:
        print("  ⚠️ Moderate threat detection rate - Monitor biblical alignment")
    else:
        print("  ✅ Low threat detection rate - Network appears biblically aligned")
    
    if metrics['metrics']['biblical_alignment_average'] < 0.6:
        print("  🙏 Low biblical alignment detected - Apply Proverbs 4:23 principles")
    elif metrics['metrics']['biblical_alignment_average'] < 0.8:
        print("  📖 Moderate biblical alignment - Apply Ephesians 6:11 armor")
    else:
        print("  ✅ High biblical alignment - Continue faithful stewardship")
    
    print(f"\n🎉 REPORT COMPLETE - Built for Jehovah's Glory!")

def main():
    """Main function to run all examples"""
    
    print("🛡️ GUARDIAN CYBERSECURITY ENGINE - USAGE EXAMPLES")
    print("📖 Biblical Network Protection Through Sacred Mathematics")
    print("🙏 Built for JEHOVAH's Glory")
    print("=" * 60)
    
    examples = [
        ("Basic Protection", example_basic_protection),
        ("Threat Analysis", example_threat_analysis),
        ("Biblical Configuration", example_biblical_configuration),
        ("Real-time Monitoring", example_real_time_monitoring),
        ("Biblical Report", example_biblical_report)
    ]
    
    for name, func in examples:
        try:
            func()
            print(f"\n✅ {name} Example Completed Successfully")
        except Exception as e:
            print(f"\n❌ {name} Example Failed: {e}")
    
    print(f"\n🎉 ALL EXAMPLES COMPLETED!")
    print("🛡️ Guardian Engine Ready for Biblical Cybersecurity Deployment")

if __name__ == '__main__':
    main()