        // 获取DOM元素
        const refreshBtn = document.getElementById('refreshBtn');
        const clearBtn = document.getElementById('clearBtn');
        const dataContainer = document.getElementById('dataContainer');
        const statusEl = document.getElementById('status');
        
        // 获取数据的函数
        async function fetchData() {
            try {
                statusEl.textContent = '正在加载数据...';
                const response = await fetch('/api/data');
                const result = await response.json();
                
                if (response.ok) {
                    displayData(result.data);
                } else {
                    statusEl.textContent = '获取数据失败: ' + result.error;
                }
            } catch (error) {
                statusEl.textContent = '请求失败: ' + error.message;
            }
        }
        
        // 显示数据的函数
        function displayData(data) {
            if (data.length === 0) {
                dataContainer.innerHTML = '<div class="status">暂无数据</div>';
                return;
            }
            
            let html = '';
            data.forEach((item, index) => {
                html += `
                    <div class="data-item">
                        <div class="timestamp">数据项 ${index + 1}</div>
                        <div class="json-content">${JSON.stringify(item, null, 2)}</div>
                    </div>
                `;
            });
            
            dataContainer.innerHTML = html;
            statusEl.textContent = `已加载 ${data.length} 条数据`;
        }
        
        // 清空数据的函数
        async function clearData() {
            if (!confirm('确定要清空所有数据吗？')) return;
            
            try {
                const response = await fetch('/api/clear', {
                    method: 'POST'
                });
                
                const result = await response.json();
                
                if (response.ok) {
                    alert('数据已清空');
                    fetchData();
                } else {
                    alert('清空数据失败: ' + result.error);
                }
            } catch (error) {
                alert('请求失败: ' + error.message);
            }
        }
        
        // 添加事件监听
        refreshBtn.addEventListener('click', fetchData);
        clearBtn.addEventListener('click', clearData);
        
        // 页面加载时获取数据
        document.addEventListener('DOMContentLoaded', fetchData);
        
        // 可选：定时刷新数据（每10秒）
        setInterval(fetchData, 10000);