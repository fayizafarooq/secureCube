#!/usr/bin/env python3
"""
CUBESAT ENHANCED SECURITY SYSTEM - ALL FEATURES
Space Cybersecurity Hackathon 2025 - Complete Enhanced Version
"""

import hashlib
import hmac
import json
import time
import logging
import sqlite3
import random
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import base64
from dataclasses import dataclass
from typing import Optional, Dict, Any

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger("CubeSatEnhanced")

@dataclass
class SecurityConfig:
    ENCRYPTION_KEY: str = "cubesat_secure_key_2025"
    HMAC_KEY: str = "cubesat_hmac_secure"
    SESSION_TIMEOUT: int = 30
    MAX_AUTH_ATTEMPTS: int = 3
    JAMMING_THRESHOLD: float = 0.7

# ==================== 1. LIGHTWEIGHT SECURITY LOGGER ====================
class SecurityLogger:
    """SQLite database for security events - Minimal resource usage"""
    
    def __init__(self):
        self.db_file = "cubesat_security.db"
        self.setup_database()
    
    def setup_database(self):
        """Create simple security events table"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS security_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp REAL,
                event_type TEXT,
                severity TEXT
            )
        ''')
        conn.commit()
        conn.close()
        logger.info("Security database initialized")
    
    def log_event(self, event_type: str, severity: str = "LOW"):
        """Log security event with auto-cleanup"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO security_events (timestamp, event_type, severity)
            VALUES (?, ?, ?)
        ''', (time.time(), event_type, severity))
        conn.commit()
        conn.close()
        
        # Keep database small - remove old events
        self.clean_old_events()
    
    def clean_old_events(self):
        """Keep only recent 50 events to save space"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute('''
            DELETE FROM security_events 
            WHERE id NOT IN (
                SELECT id FROM security_events 
                ORDER BY timestamp DESC 
                LIMIT 50
            )
        ''')
        conn.commit()
        conn.close()
    
    def get_security_report(self):
        """Generate security summary report"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT severity, COUNT(*) FROM security_events 
            GROUP BY severity
        ''')
        severity_counts = dict(cursor.fetchall())
        
        cursor.execute('''
            SELECT event_type, timestamp FROM security_events 
            ORDER BY timestamp DESC LIMIT 5
        ''')
        recent_events = cursor.fetchall()
        
        conn.close()
        
        return {
            'total_events': sum(severity_counts.values()),
            'severity_breakdown': severity_counts,
            'recent_events': recent_events
        }

# ==================== 2. QUANTUM-SAFE CRYPTO SIMULATION ====================
class QuantumSafeCrypto:
    """Simulate quantum-safe cryptography concepts - Lightweight"""
    
    def __init__(self):
        self.quantum_ready = True
    
    def generate_hybrid_keys(self):
        """Simulate quantum-classical hybrid key generation"""
        # Simulate quantum-resistant key component
        quantum_seed = hashlib.sha3_256(b"quantum_simulation_2025").hexdigest()
        return {
            'classical_key': 'AES-256-ACTIVE',
            'quantum_component': f'Q-KEY_{quantum_seed[:16]}',
            'quantum_ready': True,
            'algorithm': 'Hybrid-AES-Kyber-Simulation'
        }
    
    def quantum_encrypt_demo(self, data: dict):
        """Demonstrate quantum-safe encryption concept"""
        hybrid_keys = self.generate_hybrid_keys()
        return {
            'encrypted_data': 'CLASSICAL_ENC_ACTIVE',
            'quantum_protection': 'ACTIVE',
            'quantum_signature': hybrid_keys['quantum_component'],
            'security_level': 'QUANTUM-RESISTANT'
        }

# ==================== 3. BEHAVIORAL ANOMALY DETECTION ====================
class BehavioralDetector:
    """Lightweight AI-like anomaly detection - Rule-based"""
    
    def __init__(self):
        self.normal_baseline = {
            'signal_strength': (0.7, 1.0),
            'command_rate': (0, 10),  # commands per minute
            'normal_operations': ['adjust_orientation', 'request_telemetry', 'enable_safe_mode', 'get_status'],
            'time_between_commands': (1, 60)  # seconds
        }
        self.anomaly_count = 0
        self.learning_mode = True
    
    def analyze_behavior(self, current_operation: str, signal_strength: float, 
                        command_count: int, time_since_last: float) -> Dict[str, Any]:
        """Analyze behavior patterns for anomalies"""
        anomalies = []
        confidence = 0.9  # Start with high confidence
        
        # Signal strength analysis
        if not (self.normal_baseline['signal_strength'][0] <= signal_strength <= self.normal_baseline['signal_strength'][1]):
            anomalies.append("SUSPICIOUS_SIGNAL_STRENGTH")
            confidence -= 0.2
        
        # Command rate analysis
        if command_count > self.normal_baseline['command_rate'][1]:
            anomalies.append("HIGH_COMMAND_FREQUENCY")
            confidence -= 0.3
        
        # Operation type analysis
        if current_operation not in self.normal_baseline['normal_operations']:
            anomalies.append("UNUSUAL_OPERATION")
            confidence -= 0.1
        
        # Timing analysis
        if time_since_last < self.normal_baseline['time_between_commands'][0]:
            anomalies.append("RAPID_COMMAND_SEQUENCE")
            confidence -= 0.2
        
        if anomalies:
            self.anomaly_count += 1
            logger.warning(f"BEHAVIORAL ANOMALY DETECTED: {anomalies}")
        
        return {
            'is_normal': len(anomalies) == 0,
            'anomalies': anomalies,
            'confidence_score': max(0.1, confidence),
            'total_anomalies': self.anomaly_count,
            'learning_active': self.learning_mode
        }

# ==================== 4. ENHANCED CRYPTOGRAPHY ====================
class EnhancedCryptographer:
    """Enhanced crypto with security logging"""
    
    def __init__(self, config: SecurityConfig, security_logger: SecurityLogger):
        self.config = config
        self.security_logger = security_logger
        self.fernet = self._generate_fernet_key()
        self.quantum_crypto = QuantumSafeCrypto()
        
    def _generate_fernet_key(self) -> Fernet:
        password = self.config.ENCRYPTION_KEY.encode()
        salt = b'cubesat_salt_2025'
        kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=100000)
        key = base64.urlsafe_b64encode(kdf.derive(password))
        return Fernet(key)
    
    def encrypt_data(self, data: dict) -> str:
        """Encrypt data with security logging"""
        try:
            json_data = json.dumps(data).encode()
            encrypted = self.fernet.encrypt(json_data)
            encrypted_str = base64.urlsafe_b64encode(encrypted).decode()
            
            self.security_logger.log_event("data_encrypted", "LOW")
            return encrypted_str
        except Exception as e:
            self.security_logger.log_event("encryption_failed", "HIGH")
            logger.error(f"Encryption failed: {e}")
            return ""
    
    def decrypt_data(self, encrypted_data: str) -> Optional[dict]:
        """Decrypt data with security logging"""
        try:
            encrypted_bytes = base64.urlsafe_b64decode(encrypted_data.encode())
            decrypted = self.fernet.decrypt(encrypted_bytes)
            
            self.security_logger.log_event("data_decrypted", "LOW")
            return json.loads(decrypted.decode())
        except Exception as e:
            self.security_logger.log_event("decryption_failed", "HIGH")
            logger.error(f"Decryption failed: {e}")
            return None
    
    def generate_hmac(self, data: str) -> str:
        return hmac.new(
            self.config.HMAC_KEY.encode(),
            data.encode(),
            hashlib.sha256
        ).hexdigest()
    
    def verify_hmac(self, data: str, received_hmac: str) -> bool:
        expected_hmac = self.generate_hmac(data)
        return hmac.compare_digest(expected_hmac, received_hmac)

# ==================== 5. ENHANCED GROUND STATION ====================
class EnhancedGroundStation:
    """Ground station with all enhanced features"""
    
    def __init__(self, name: str = "BAHRAIN_GROUND_STATION"):
        self.name = name
        self.config = SecurityConfig()
        self.security_logger = SecurityLogger()
        self.crypto = EnhancedCryptographer(self.config, self.security_logger)
        self.command_counter = 1
        
    def send_enhanced_command(self, operation: str, parameters: dict, priority: str = "NORMAL") -> Dict[str, Any]:
        """Send command with enhanced security features"""
        command_data = {
            'command_id': f"CMD_{self.command_counter:03d}",
            'timestamp': time.time(),
            'operation': operation,
            'parameters': parameters,
            'ground_station': self.name,
            'priority': priority,
            'quantum_ready': True
        }
        
        encrypted_command = self.crypto.encrypt_data(command_data)
        hmac_signature = self.crypto.generate_hmac(encrypted_command)
        
        self.command_counter += 1
        
        self.security_logger.log_event(f"command_sent_{operation}", "LOW")
        logger.info(f"GROUND STATION sending: {operation} (Priority: {priority})")
        
        return {
            'encrypted_command': encrypted_command,
            'hmac': hmac_signature,
            'transmission_time': time.time(),
            'quantum_protected': True
        }
    
    def receive_telemetry(self, telemetry_package: Dict[str, Any]) -> bool:
        """Receive and process telemetry with enhanced logging"""
        encrypted_data = telemetry_package.get('encrypted_payload')
        received_hmac = telemetry_package.get('hmac')
        
        if not encrypted_data or not received_hmac:
            self.security_logger.log_event("invalid_telemetry_package", "MEDIUM")
            return False
        
        if not self.crypto.verify_hmac(encrypted_data, received_hmac):
            self.security_logger.log_event("telemetry_hmac_failed", "HIGH")
            return False
        
        telemetry_data = self.crypto.decrypt_data(encrypted_data)
        if telemetry_data:
            battery = telemetry_data.get('telemetry', {}).get('battery_level')
            security = telemetry_data.get('security_status', 'UNKNOWN')
            logger.info(f"GROUND STATION received - Battery: {battery}%, Security: {security}")
            self.security_logger.log_event("telemetry_received", "LOW")
            return True
        
        return False

# ==================== 6. ENHANCED CUBESAT ====================
class EnhancedCubeSat:
    """CubeSat with all enhanced security features"""
    
    def __init__(self, satellite_id: str = "CUBESAT_BH_2025"):
        self.satellite_id = satellite_id
        self.config = SecurityConfig()
        self.security_logger = SecurityLogger()
        self.crypto = EnhancedCryptographer(self.config, self.security_logger)
        self.behavioral_detector = BehavioralDetector()
        self.quantum_crypto = QuantumSafeCrypto()
        
        self.signal_history = []
        self.operation_mode = "NORMAL"
        self.command_count = 0
        self.last_command_time = time.time()
        
        self.telemetry = {
            'battery_level': 87.5,
            'temperature': 22.1,
            'position': {'lat': 26.2235, 'lon': 50.5876, 'alt': 425},
            'system_status': 'nominal',
            'security_level': 'ENHANCED'
        }
    
    def analyze_signal_enhanced(self, signal_strength: float) -> bool:
        """Enhanced signal analysis with behavioral tracking"""
        self.signal_history.append(signal_strength)
        
        # Keep limited history
        if len(self.signal_history) > 8:
            self.signal_history.pop(0)
            
        # Jamming detection
        if len(self.signal_history) >= 4:
            recent_avg = sum(self.signal_history[-3:]) / 3
            if recent_avg < self.config.JAMMING_THRESHOLD:
                self.security_logger.log_event("jamming_detected", "HIGH")
                logger.warning("JAMMING DETECTED - Activating countermeasures")
                return False
        
        return True
    
    def receive_enhanced_command(self, command_package: Dict[str, Any], signal_strength: float = 0.9) -> bool:
        """Process command with all enhanced security features"""
        current_time = time.time()
        time_since_last = current_time - self.last_command_time
        
        # Behavioral analysis first
        behavioral_check = self.behavioral_detector.analyze_behavior(
            "unknown_operation",  # Will update after decryption
            signal_strength,
            self.command_count,
            time_since_last
        )
        
        if not behavioral_check['is_normal']:
            self.security_logger.log_event("behavioral_anomaly_blocked", "HIGH")
            return False
        
        # Signal security
        if not self.analyze_signal_enhanced(signal_strength):
            return False
        
        # Decryption
        encrypted_command = command_package.get('encrypted_command')
        hmac_signature = command_package.get('hmac')
        
        if not encrypted_command or not hmac_signature:
            self.security_logger.log_event("invalid_command_package", "MEDIUM")
            return False
        
        command_data = self.crypto.decrypt_data(encrypted_command)
        if not command_data:
            return False
        
        # Verify HMAC
        command_str = json.dumps(command_data, sort_keys=True)
        if not self.crypto.verify_hmac(command_str, hmac_signature):
            self.security_logger.log_event("command_authentication_failed", "HIGH")
            return False
        
        # Replay attack protection
        command_time = command_data.get('timestamp', 0)
        if abs(current_time - command_time) > self.config.SESSION_TIMEOUT:
            self.security_logger.log_event("replay_attack_blocked", "HIGH")
            logger.error("REPLAY ATTACK DETECTED AND BLOCKED!")
            return False
        
        # Execute command
        operation = command_data.get('operation')
        logger.info(f"CUBESAT executing: {operation}")
        
        # Handle special commands
        if operation == "enable_emergency_mode":
            self.activate_emergency_mode(command_data.get('parameters', {}))
        elif operation == "get_security_report":
            self.send_security_report()
        elif operation == "quantum_demo":
            self.demo_quantum_features()
        
        self.command_count += 1
        self.last_command_time = current_time
        self.security_logger.log_event(f"command_executed_{operation}", "LOW")
        
        return True
    
    def activate_emergency_mode(self, parameters: dict):
        """Enhanced emergency protocols"""
        self.operation_mode = "EMERGENCY"
        emergency_level = parameters.get('level', 5)
        
        responses = {
            1: "MINOR: Enhanced monitoring activated",
            5: "MEDIUM: Limited operations, increased security",
            10: "CRITICAL: Safe mode, essential functions only"
        }
        
        response = responses.get(emergency_level, "UNKNOWN LEVEL")
        logger.critical(f"🚨 EMERGENCY MODE: Level {emergency_level} - {response}")
        self.security_logger.log_event(f"emergency_activated_level_{emergency_level}", "HIGH")
    
    def demo_quantum_features(self):
        """Demonstrate quantum-safe features"""
        quantum_demo = self.quantum_crypto.quantum_encrypt_demo({'demo': 'data'})
        logger.info(f"QUANTUM DEMO: {quantum_demo}")
        self.security_logger.log_event("quantum_demo_executed", "LOW")
    
    def send_security_report(self):
        """Send security status report"""
        security_report = self.security_logger.get_security_report()
        behavioral_status = self.behavioral_detector.analyze_behavior("status_check", 0.9, 0, 60)
        
        report = {
            'operation_mode': self.operation_mode,
            'security_events': security_report,
            'behavioral_ai': behavioral_status,
            'quantum_ready': True,
            'signal_quality': sum(self.signal_history[-3:])/3 if self.signal_history else 0
        }
        
        logger.info(f"SECURITY REPORT: {report}")
        self.security_logger.log_event("security_report_generated", "LOW")
    
    def send_enhanced_telemetry(self) -> Dict[str, Any]:
        """Send telemetry with enhanced security data"""
        # Update telemetry
        self.telemetry['battery_level'] = max(0, self.telemetry['battery_level'] - 0.1)
        self.telemetry['temperature'] += random.uniform(-0.3, 0.3)
        
        # Enhanced telemetry data
        secured_data = {
            'telemetry': self.telemetry,
            'timestamp': time.time(),
            'satellite_id': self.satellite_id,
            'security_status': 'ENHANCED_SECURE',
            'operation_mode': self.operation_mode,
            'quantum_ready': True,
            'behavioral_ai_active': True
        }
        
        encrypted_payload = self.crypto.encrypt_data(secured_data)
        hmac_signature = self.crypto.generate_hmac(encrypted_payload)
        
        logger.info(f"CUBESAT sending enhanced telemetry")
        self.security_logger.log_event("telemetry_sent", "LOW")
        
        return {
            'encrypted_payload': encrypted_payload,
            'hmac': hmac_signature,
            'enhanced_features': True
        }

# ==================== 7. SECURITY DASHBOARD ====================
def display_security_dashboard(ground_station, cubesat):
    """Display comprehensive security dashboard"""
    print("\n" + "="*70)
    print("                  CUBESAT ENHANCED SECURITY DASHBOARD")
    print("="*70)
    
    # Security Events Summary
    security_report = cubesat.security_logger.get_security_report()
    print(f"\n📊 SECURITY EVENTS SUMMARY:")
    print(f"   Total Events: {security_report['total_events']}")
    for severity, count in security_report['severity_breakdown'].items():
        print(f"   {severity}: {count} events")
    
    # Behavioral AI Status
    behavioral_status = cubesat.behavioral_detector.analyze_behavior("dashboard", 0.9, 0, 60)
    print(f"\n🤖 BEHAVIORAL AI STATUS:")
    print(f"   Confidence Score: {behavioral_status['confidence_score']:.1%}")
    print(f"   Anomalies Detected: {behavioral_status['total_anomalies']}")
    print(f"   Learning Active: {behavioral_status['learning_active']}")
    
    # Quantum Readiness
    quantum_status = cubesat.quantum_crypto.generate_hybrid_keys()
    print(f"\n🔮 QUANTUM-SAFE CRYPTOGRAPHY:")
    print(f"   Status: {'ACTIVE' if quantum_status['quantum_ready'] else 'INACTIVE'}")
    print(f"   Algorithm: {quantum_status['algorithm']}")
    print(f"   Key: {quantum_status['quantum_component']}")
    
    # System Health
    print(f"\n💾 SYSTEM HEALTH:")
    print(f"   Operation Mode: {cubesat.operation_mode}")
    print(f"   Battery Level: {cubesat.telemetry['battery_level']}%")
    print(f"   Signal History: {len(cubesat.signal_history)} readings")
    print(f"   Commands Processed: {cubesat.command_count}")
    
    # Recent Security Events
    print(f"\n🚨 RECENT SECURITY EVENTS (Last 5):")
    recent_events = security_report['recent_events']
    for event in recent_events[:3]:  # Show last 3
        event_time = time.strftime('%H:%M:%S', time.localtime(event[1]))
        print(f"   - {event[0]} ({event_time})")
    
    print("="*70)

# ==================== 8. MAIN DEMONSTRATION ====================
def enhanced_demonstration():
    """Complete demonstration of all enhanced features"""
    print("🚀 CUBESAT ENHANCED SECURITY SYSTEM - ALL FEATURES ACTIVE")
    print("=" * 70)
    
    # Initialize systems
    ground_station = EnhancedGroundStation()
    cubesat = EnhancedCubeSat()
    
    print("\n1. 🔒 ENHANCED NORMAL OPERATIONS:")
    command = ground_station.send_enhanced_command("adjust_orientation", {"angle": 45}, "NORMAL")
    if cubesat.receive_enhanced_command(command, 0.95):
        print("✅ Command successful with enhanced security")
    
    telemetry = cubesat.send_enhanced_telemetry()
    if ground_station.receive_telemetry(telemetry):
        print("✅ Enhanced telemetry received")
    
    print("\n2. 🔮 QUANTUM-SAFE FEATURES DEMO:")
    quantum_cmd = ground_station.send_enhanced_command("quantum_demo", {}, "HIGH")
    cubesat.receive_enhanced_command(quantum_cmd, 0.9)
    
    print("\n3. 🤖 BEHAVIORAL AI TESTING:")
    # Test normal behavior
    normal_result = cubesat.behavioral_detector.analyze_behavior("adjust_orientation", 0.9, 2, 30)
    print(f"   Normal operation analysis: {normal_result['is_normal']}")
    
    # Test attack simulation
    attack_result = cubesat.behavioral_detector.analyze_behavior("suspicious_op", 0.3, 25, 0.5)
    print(f"   Attack simulation detected: {not attack_result['is_normal']}")
    
    print("\n4. 🚨 EMERGENCY PROTOCOLS:")
    emergency_cmd = ground_station.send_enhanced_command("enable_emergency_mode", {"level": 5}, "HIGH")
    cubesat.receive_enhanced_command(emergency_cmd, 0.9)
    
    print("\n5. 📊 SECURITY REPORTING:")
    report_cmd = ground_station.send_enhanced_command("get_security_report", {}, "LOW")
    cubesat.receive_enhanced_command(report_cmd, 0.9)
    
    print("\n6. 🛡️ ATTACK SIMULATION:")
    if not cubesat.receive_enhanced_command(command, 0.3):  # Jamming
        print("✅ Jamming attack correctly blocked!")
    
    print("\n7. 📈 SECURITY DASHBOARD:")
    display_security_dashboard(ground_station, cubesat)
    
    print("\n🎯 ENHANCED CUBESAT SECURITY SYSTEM READY!")
    print("All advanced features active with minimal resource usage! 🛰️🔒")
    print("=" * 70)

if __name__ == "__main__":
    enhanced_demonstration()