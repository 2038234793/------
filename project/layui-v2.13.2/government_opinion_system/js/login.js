// 初始化layui模块
layui.use(['form', 'layer', 'jquery'], function() {
    var form = layui.form;
    var layer = layui.layer;
    var $ = layui.jquery;
    
    // 表单验证规则
    form.verify({
        username: function(value) {
            if (value.length === 0) {
                return '用户名不能为空';
            }
        },
        password: function(value) {
            if (value.length === 0) {
                return '密码不能为空';
            }
        }
    });
    
    // 密码加密函数（使用简单的base64编码作为示例，实际应该使用更安全的加密方式）
    function encryptPassword(password) {
        // 这里仅作示例，实际项目中应使用更安全的加密方式
        // 如：使用SHA-256等哈希算法，或者在前端进行RSA加密
        if (typeof btoa !== 'undefined') {
            return btoa(unescape(encodeURIComponent(password)));
        } else {
            // 兼容不支持btoa的环境
            return password;
        }
    }
    
    // 表单提交事件
    form.on('submit(loginSubmit)', function(data) {
        // 阻止默认提交
        return false;
        
        // 加密密码
        var encryptedPassword = encryptPassword(data.field.password);
        
        // 显示加载提示
        var loading = layer.load(2, {
            shade: [0.3, '#fff']
        });
        
        // 模拟登录请求
        setTimeout(function() {
            layer.close(loading);
            
            // 这里是模拟登录逻辑，实际项目中应该调用后端API
            // 用户名和密码验证（演示用）
            if (data.field.username === 'admin' && data.field.password === 'admin123') {
                // 保存用户信息到本地存储
                localStorage.setItem('userInfo', JSON.stringify({
                    username: data.field.username,
                    role: 'admin',  // 管理员角色
                    loginTime: new Date().getTime()
                }));
                
                // 记住登录状态
                if (data.field.remember) {
                    localStorage.setItem('rememberLogin', 'true');
                } else {
                    localStorage.removeItem('rememberLogin');
                }
                
                // 登录成功提示
                layer.msg('登录成功，正在跳转...', {
                    icon: 1,
                    time: 1500
                }, function() {
                    // 跳转到首页
                    window.location.href = 'pages/index.html';
                });
            } else if (data.field.username === 'user' && data.field.password === 'user123') {
                // 普通用户登录
                localStorage.setItem('userInfo', JSON.stringify({
                    username: data.field.username,
                    role: 'user',  // 普通用户角色
                    loginTime: new Date().getTime()
                }));
                
                if (data.field.remember) {
                    localStorage.setItem('rememberLogin', 'true');
                }
                
                layer.msg('登录成功，正在跳转...', {
                    icon: 1,
                    time: 1500
                }, function() {
                    window.location.href = 'pages/index.html';
                });
            } else {
                // 登录失败提示
                layer.msg('用户名或密码错误', {
                    icon: 2,
                    time: 2000
                });
            }
        }, 1000);
    });
    
    // 检查是否记住了登录状态
    function checkRememberLogin() {
        var rememberLogin = localStorage.getItem('rememberLogin');
        if (rememberLogin === 'true') {
            // 模拟自动填充用户名（实际项目中可以从本地存储读取）
            $('#remember').prop('checked', true);
            form.render('checkbox');
        }
    }
    
    // 页面加载完成后执行
    $(function() {
        checkRememberLogin();
    });
    
    // 添加键盘事件，支持回车登录
    $(document).on('keypress', function(e) {
        if (e.keyCode === 13) {
            $('#loginForm').submit();
        }
    });
});