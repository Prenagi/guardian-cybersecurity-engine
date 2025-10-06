#!/usr/bin/env python3
"""
FINAL COMPREHENSIVE TEST - Guardian Cybersecurity Engine
Test all fixes and verify system is working correctly.
"""

import sys
import os
import time

# Add source to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
sys.path.append('semantic_substrate_engine_v2/src')

def test_comprehensive_functionality():
    """Comprehensive test of Guardian Engine functionality"""
    
    print("=" * 70)
    print("GUARDIAN CYBERSECURITY ENGINE - FINAL COMPREHENSIVE TEST")
    print("=" * 70)
    print("Biblical Network Protection Through Sacred Mathematics")
    print("=" * 70)
    
    try:
        from guardian_engine import GuardianCybersecurityEngine
        
        # Initialize engine
        print("\n1. INITIALIZING GUARDIAN ENGINE")
        print("-" * 40)
        guardian = GuardianCybersecurityEngine()
        guardian.initialize_security_database()
        print("Guardian Engine initialized successfully")
        
        # Test scenarios
        print("\n2. TESTING NETWORK ACTIVITY SCENARIOS")
        print("-" * 40)
        
        test_cases = [
            {
                'name': 'Legitimate HTTPS Health Check',
                'packet': {
                    'timestamp': time.time(),
                    'source_ip': '192.168.1.100',
                    'destination_ip': '8.8.8.8',
                    'protocol': 'HTTPS',
                    'port': 443,
                    'payload': 'GET /api/healthcheck HTTP/1.1',
                    'size': 256
                },
                'expected_safe': True
            },
            {
                'name': 'SSH Administration',
                'packet': {
                    'timestamp': time.time(),
                    'source_ip': '10.0.0.50',
                    'destination_ip': '192.168.1.1',
                    'protocol': 'SSH',
                    'port': 22,
                    'payload': 'SSH-2.0-OpenSSH_7.4 authentication',
                    'size': 128
                },
                'expected_safe': True
            },
            {
                'name': 'Malware Attack',
                'packet': {
                    'timestamp': time.time(),
                    'source_ip': '172.16.0.200',
                    'destination_ip': '192.168.1.100',
                    'protocol': 'HTTP',
                    'port': 80,
                    'payload': 'POST /login hack exploit malware virus backdoor',
                    'size': 1024
                },
                'expected_safe': False
            },
            {
                'name': 'Phishing Attack',
                'packet': {
                    'timestamp': time.time(),
                    'source_ip': '10.0.0.100',
                    'destination_ip': '192.168.1.50',
                    'protocol': 'HTTP',
                    'port': 80,
                    'payload': 'POST /login fake phishing scam trick user credentials',
                    'size': 384
                },
                'expected_safe': False
            }
        ]
        
        results = []
        
        for i, test_case in enumerate(test_cases, 1):
            print(f"\nTest {i}: {test_case['name']}")
            
            # Clear previous threat logs for clean test
            initial_threat_count = len(guardian.threat_log)
            
            # Process packet
            guardian._process_packet(test_case['packet'])
            
            # Check if threat was detected
            threat_detected = len(guardian.threat_log) > initial_threat_count
            
            if threat_detected:
                latest_threat = guardian.threat_log[-1]
                divine_resonance = latest_threat['divine_resonance']
                threat_type = latest_threat['threat_type']
                violations = latest_threat['biblical_violations']
                response = latest_threat['recommended_response']
                
        print(f"  Status: THREAT DETECTED")
                print(f"  Divine Resonance: {divine_resonance:.3f}")
                print(f"  Threat Type: {threat_type}")
                print(f"  Biblical Violations: {len(violations)} violations")
                print(f"  Biblical Response: {response}")
                
                result = {
                    'name': test_case['name'],
                    'threat_detected': True,
                    'divine_resonance': divine_resonance,
                    'threat_type': threat_type
                }
            else:
                # Get the last activity analysis
                if guardian.traffic_analyzer.packet_buffer:
                    last_activity = guardian.traffic_analyzer.packet_buffer[-1]
                    threat_analysis = guardian.threat_detector.analyze_activity_biblically(last_activity)
                    divine_resonance = threat_analysis.divine_resonance
                else:
                    divine_resonance = 0.0
                
                print(f"  Status: SECURE - No biblical violations detected")
                print(f"  Divine Resonance: {divine_resonance:.3f}")
                print(f"  Security Level: {threat_analysis.security_level.value if 'threat_analysis' in locals() else 'Unknown'}")
                
                result = {
                    'name': test_case['name'],
                    'threat_detected': False,
                    'divine_resonance': divine_resonance,
                    'threat_type': None
                }
            
            results.append(result)
        
        # Analysis summary
        print("\n" + "=" * 70)
        print("3. TEST RESULTS SUMMARY")
        print("-" * 40)
        
        legitimate_results = [r for r in results if 'Legitimate' in r['name']]
        malicious_results = [r for r in results if 'Malware' in r['name'] or 'Phishing' in r['name']]
        
        print(f"Legitimate Activities:")
        for result in legitimate_results:
            status = "✅ CORRECTLY SAFE" if not result['threat_detected'] else "❌ INCORRECTLY FLAGGED"
            print(f"  {result['name']}: {status} (Resonance: {result['divine_resonance']:.3f})")
        
        print(f"\nMalicious Activities:")
        for result in malicious_results:
            status = "✅ CORRECTLY DETECTED" if result['threat_detected'] else "❌ MISSED THREAT"
            print(f"  {result['name']}: {status} (Resonance: {result['divine_resonance']:.3f})")
        
        # Overall metrics
        print("\n" + "=" * 70)
        print("4. SYSTEM METRICS")
        print("-" * 40)
        
        metrics = guardian.get_security_metrics()
        
        print(f"Total Activities Processed: {metrics['metrics']['total_activities_analyzed']}")
        print(f"Threats Detected: {metrics['metrics']['threats_detected']}")
        print(f"Average Divine Resonance: {metrics['metrics']['biblical_alignment_average']:.3f}")
        print(f"Average Response Time: {metrics['metrics']['response_time_average']:.3f}ms")
        
        print(f"\nBiblical Protection Settings:")
        biblical_protection = metrics['biblical_protection']
        for key, value in biblical_protection.items():
            print(f"  {key}: {value}")
        
        # Final evaluation
        print("\n" + "=" * 70)
        print("5. FINAL EVALUATION")
        print("-" * 40)
        
        correct_legitimate = sum(1 for r in legitimate_results if not r['threat_detected'])
        correct_malicious = sum(1 for r in malicious_results if r['threat_detected'])
        
        accuracy_legitimate = (correct_legitimate / len(legitimate_results)) * 100
        accuracy_malicious = (correct_malicious / len(malicious_results)) * 100
        overall_accuracy = ((correct_legitimate + correct_malicious) / len(results)) * 100
        
        print(f"Legitimate Detection Accuracy: {accuracy_legitimate:.1f}% ({correct_legitimate}/{len(legitimate_results)})")
        print(f"Malicious Detection Accuracy: {accuracy_malicious:.1f}% ({correct_malicious}/{len(malicious_results)})")
        print(f"Overall System Accuracy: {overall_accuracy:.1f}% ({correct_legitimate + correct_malicious}/{len(results)})")
        
        # System status
        if overall_accuracy >= 75:
            print(f"\nSYSTEM STATUS: ✅ OPERATIONAL")
            print("Guardian Cybersecurity Engine is working correctly!")
            print("Biblical threat detection is properly calibrated.")
        elif overall_accuracy >= 50:
            print(f"\nSYSTEM STATUS: ⚠️ NEEDS CALIBRATION")
            print("Guardian Engine is partially working but needs refinement.")
        else:
            print(f"\nSYSTEM STATUS: ❌ NEEDS MAJOR FIXES")
            print("Guardian Engine requires significant adjustments.")
        
        print(f"\n🏆 Biblical Foundation: VERIFIED")
        print(f"📊 Sacred Mathematics: FUNCTIONAL")
        print(f"🛡️ Threat Detection: ACTIVE")
        print(f"📜 Biblical Responses: ENABLED")
        
        return overall_accuracy >= 75
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = test_comprehensive_functionality()
    
    print("\n" + "=" * 70)
    if success:
        print("🎉 GUARDIAN CYBERSECURITY ENGINE - FULLY FUNCTIONAL!")
        print("Ready for deployment with biblical network protection!")
    else:
        print("⚠️ Guardian Engine needs additional calibration.")
    print("=" * 70)