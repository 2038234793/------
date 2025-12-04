// 全局JavaScript功能

// 页面加载完成后执行
document.addEventListener('DOMContentLoaded', function() {
    // 初始化工具提示（如果需要）
    initTooltips();
    
    // 初始化模态框（如果需要）
    initModals();
    
    // 初始化日期选择器（如果需要）
    initDatePickers();
    
    // 添加滚动到顶部按钮功能
    initScrollToTop();
    
    // 添加表格行悬停效果
    enhanceTables();
});

// 初始化工具提示
function initTooltips() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

// 初始化模态框
function initModals() {
    // 可以在这里添加模态框相关的自定义逻辑
    // 例如表单提交、数据处理等
}

// 初始化日期选择器
function initDatePickers() {
    // 如果使用第三方日期选择器库，可以在这里初始化
    // 例如 flatpickr、datepicker.js 等
}

// 滚动到顶部按钮
function initScrollToTop() {
    const scrollTopBtn = document.createElement('button');
    scrollTopBtn.id = 'scrollTopBtn';
    scrollTopBtn.className = 'btn btn-primary rounded-circle fixed-bottom m-4';
    scrollTopBtn.style.display = 'none';
    scrollTopBtn.innerHTML = '<i class="bi bi-arrow-up"></i>';
    scrollTopBtn.title = '回到顶部';
    
    // 如果没有Bootstrap图标，可以使用Unicode字符
    if (!scrollTopBtn.querySelector('i')) {
        scrollTopBtn.textContent = '↑';
    }
    
    document.body.appendChild(scrollTopBtn);
    
    // 监听滚动事件
    window.addEventListener('scroll', function() {
        if (window.pageYOffset > 300) {
            scrollTopBtn.style.display = 'block';
        } else {
            scrollTopBtn.style.display = 'none';
        }
    });
    
    // 添加点击事件
    scrollTopBtn.addEventListener('click', function() {
        window.scrollTo({
            top: 0,
            behavior: 'smooth'
        });
    });
}

// 增强表格交互
function enhanceTables() {
    const tables = document.querySelectorAll('.table');
    tables.forEach(table => {
        const rows = table.querySelectorAll('tbody tr');
        rows.forEach(row => {
            // 鼠标悬停效果
            row.addEventListener('mouseenter', function() {
                this.classList.add('bg-light');
            });
            
            row.addEventListener('mouseleave', function() {
                this.classList.remove('bg-light');
            });
            
            // 行点击事件（如果需要）
            // 例如跳转到详情页
            const link = row.querySelector('a');
            if (link) {
                row.style.cursor = 'pointer';
                row.addEventListener('click', function(e) {
                    // 如果点击的不是其他交互元素，则跟随链接
                    if (!e.target.closest('button') && !e.target.closest('a')) {
                        window.location.href = link.getAttribute('href');
                    }
                });
            }
        });
    });
}

// Ajax请求封装
function ajaxRequest(url, method, data = null, callback = null) {
    const xhr = new XMLHttpRequest();
    
    xhr.open(method, url, true);
    xhr.setRequestHeader('Content-Type', 'application/json');
    
    xhr.onload = function() {
        if (xhr.status >= 200 && xhr.status < 300) {
            const response = JSON.parse(xhr.responseText);
            if (callback) callback(null, response);
        } else {
            if (callback) callback(new Error(xhr.statusText), null);
        }
    };
    
    xhr.onerror = function() {
        if (callback) callback(new Error('网络错误'), null);
    };
    
    if (data) {
        xhr.send(JSON.stringify(data));
    } else {
        xhr.send();
    }
}

// 显示通知消息
function showNotification(message, type = 'info', duration = 3000) {
    // 创建通知元素
    const notification = document.createElement('div');
    notification.className = `alert alert-${type} position-fixed top-20 right-4 fade show z-50`;
    notification.role = 'alert';
    notification.style.maxWidth = '350px';
    notification.innerHTML = `
        <div class="d-flex justify-content-between align-items-center">
            <span>${message}</span>
            <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
        </div>
    `;
    
    document.body.appendChild(notification);
    
    // 自动关闭
    setTimeout(() => {
        notification.classList.remove('show');
        notification.classList.add('hide');
        // 动画完成后移除元素
        setTimeout(() => {
            if (notification.parentNode) {
                notification.parentNode.removeChild(notification);
            }
        }, 500);
    }, duration);
}