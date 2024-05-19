document.getElementById('login-form').addEventListener('submit', function(event) {
    event.preventDefault();
    const form = event.target;
    const formData = new FormData(form);
    const jsonData = {};
    formData.forEach((value, key) => {
        jsonData[key] = value;
    });

    fetch('/login', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(jsonData)
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            // 登录成功
            const role = data.role;
            // 弹出窗口提醒登录成功
            alert('Login successful! Redirecting to your dashboard...');
            // 根据角色重定向到不同页面
            switch (role) {
                case 'admin':
                    window.location.href = '/admin';
                    break;
                case 'student':
                    window.location.href = '/student';
                    break;
                case 'teacher':
                    window.location.href = '/teacher';
                    break;
                default:
                    alert('Unknown role');
            }
        } else {
            // 登录失败
            alert(data.message);
        }
    })
    .catch(error => {
        console.error('Error:', error);
    });
});
