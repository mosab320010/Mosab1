import logging
import datetime
import sqlite3


class AuditLogger:
    def __init__(self, db_path='btec_rebel.db'):
        self.db_path = db_path
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
    
    def log_action(self, user_id, action, details=None):
        """Log an audit event"""
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        
        c.execute('''INSERT INTO audit_log (user_id, action, timestamp) 
                     VALUES (?, ?, ?)''',
                  (user_id, action, datetime.datetime.utcnow()))
        
        conn.commit()
        conn.close()
        
        self.logger.info(f"Audit: User {user_id} performed {action}")
    
    def get_audit_logs(self, user_id=None, limit=100):
        """Retrieve audit logs"""
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        
        if user_id:
            c.execute('''SELECT * FROM audit_log WHERE user_id = ? 
                         ORDER BY timestamp DESC LIMIT ?''',
                      (user_id, limit))
        else:
            c.execute('''SELECT * FROM audit_log ORDER BY timestamp DESC LIMIT ?''',
                      (limit,))
        
        logs = c.fetchall()
        conn.close()
        
        return logs


# Convenience function
def log_audit(user_id, action, details=None):
    logger = AuditLogger()
    logger.log_action(user_id, action, details)
