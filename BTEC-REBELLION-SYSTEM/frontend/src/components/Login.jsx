import React from 'react';

const Login = ({ onLogin }) => {
    const [email, setEmail] = React.useState('');
    const [password, setPassword] = React.useState('');
    const [role, setRole] = React.useState('student');

    const handleSubmit = async (e) => {
        e.preventDefault();
        // Login logic here
        onLogin({ email, role });
    };

    return (
        <form onSubmit={handleSubmit}>
            <h2>تسجيل الدخول</h2>
            <input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="البريد الإلكتروني"
                required
            />
            <input
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="كلمة المرور"
                required
            />
            <select value={role} onChange={(e) => setRole(e.target.value)}>
                <option value="student">طالب</option>
                <option value="evaluator">مقيم</option>
                <option value="admin">مدير</option>
            </select>
            <button type="submit">دخول</button>
        </form>
    );
};

export default Login;
