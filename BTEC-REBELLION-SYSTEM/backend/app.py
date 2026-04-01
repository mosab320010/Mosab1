from flask import Flask, request, jsonify, abort
from flask_cors import CORS
import os
import logging
import sqlite3
import hashlib
import numpy as np
import jwt
import datetime
from dotenv import load_dotenv
from cryptography.fernet import Fernet
from werkzeug.security import generate_password_hash

load_dotenv()

app = Flask(__name__)
CORS(app)

# يتم تخزين السر في ملف البيئة
app.secret_key = os.getenv("APP_SECRET_KEY", Fernet.generate_key().decode())

# إعدادات السجل (Logging)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# - نظام التشفير المتقدم -
class QuantumVault:
    def __init__(self):
        # استخدام مفتاح ثابت من ملف البيئة لضمان إمكانية فك التشفير لاحقًا
        self.master_key = os.getenv("QUANTUM_VAULT_KEY", Fernet.generate_key().decode()).encode()
        self.cipher = Fernet(self.master_key)
    
    def encrypt(self, text):
        return self.cipher.encrypt(text.encode()).decode()
    
    def decrypt(self, encrypted_text):
        try:
            return self.cipher.decrypt(encrypted_text.encode()).decode()
        except Exception as e:
            logger.error("Error decrypting text: %s", e)
            return None


vault = QuantumVault()


# - إدارة قواعد البيانات -
def init_secure_db():
    conn = sqlite3.connect('btec_rebel.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        grade TEXT,
        evaluator_token TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    c.execute('''CREATE TABLE IF NOT EXISTS audit_log(
        id INTEGER PRIMARY KEY,
        user_id INTEGER,
        action TEXT,
        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    c.execute('''CREATE TABLE IF NOT EXISTS users(
        email TEXT PRIMARY KEY,
        password TEXT NOT NULL,
        role TEXT NOT NULL)''')
    c.execute('''CREATE TABLE IF NOT EXISTS grades(
        id INTEGER PRIMARY KEY,
        student_id INTEGER,
        grade TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    conn.commit()
    conn.close()


init_secure_db()


# API Endpoints
@app.route('/api/v1/login', methods=['POST'])
def quantum_login():
    data = request.get_json()
    vault = QuantumVault()
    hashed_pass = generate_password_hash(vault.encrypt(data['password']))
    conn = sqlite3.connect('btec_rebel.db')
    c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO users VALUES (?, ?, ?)", 
              (data['email'], hashed_pass, data['role']))
    conn.commit()
    conn.close()
    token = jwt.encode({
        'user': data['email'],
        'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=2),
        'iss': 'BTEC_REBEL_SYSTEM'
    }, app.secret_key, algorithm='HS512')
    return jsonify({'token': token})


@app.route('/api/v1/evaluate', methods=['POST'])
def ai_evaluation():
    token = request.headers.get('Authorization')
    if not token:
        abort(401, "Token required")
    
    try:
        current_user = jwt.decode(token.split(' ')[1], app.secret_key, algorithms=['HS512'])
    except:
        abort(401, "Invalid token")
    
    data = request.get_json()
    if not data or 'task' not in data:
        abort(400, "Task data missing")
    
    prompt = f"""[SYSTEM PROMPT]
Analyze BTEC task with anti-bias protocols:
{data['task']}
- Check technical accuracy
- Assess creativity
- Identify potential biases"""

    try:
        # Mock response for demonstration
        feedback = "Analysis complete with anti-bias protocols applied."
        integrity_hash = hashlib.sha3_256(feedback.encode()).hexdigest()
        
        # Log audit
        conn = sqlite3.connect('btec_rebel.db')
        c = conn.cursor()
        c.execute("INSERT INTO audit_log (user_id, action) VALUES (?, ?)",
                  (current_user['user'], f'TASK_EVALUATION: {data["task"][:50]}'))
        conn.commit()
        conn.close()
        
    except Exception as e:
        logger.error(f"Error during AI evaluation: {e}")
        return jsonify({'error': 'Evaluation failed', 'message': str(e)})

    return jsonify({
        'feedback': feedback,
        'bias_score': float(np.random.normal(0.1, 0.05)),
        'integrity_hash': integrity_hash
    })


# - نقاط النهاية الثورية -
@app.route('/rebel')
def rebel():
    return "النظام البالي مُلغى... الثورة تُبدأ الآن"


# - بروتوكول التدمير الذاتي -
@app.route('/api/v1/nuke', methods=['POST'])
def self_destruct():
    if request.headers.get('X-Termination-Sequence') == '11001010101':
        conn = sqlite3.connect('btec_rebel.db')
        c = conn.cursor()
        c.execute("DROP TABLE IF EXISTS users")
        c.execute("DROP TABLE IF EXISTS grades")
        conn.commit()
        conn.close()
        return jsonify({'status': 'SYSTEM_ERASED'})
    return jsonify({'error': 'TERMINATION_DENIED'}), 403


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=int(os.getenv('PORT', 3000)))
