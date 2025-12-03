// A. 設置 API 基礎 URL
// 這是您的 FastAPI 服務的根地址
const API_BASE_URL = 'http://127.0.0.1:8000'; 

// -----------------------------------------------------------------------

/**
 * 負責將取得的職缺資料顯示在網頁上
 * @param {string} cityName - 原始的城市名稱 (例如 臺北市)
 * @param {Array<Object>} jobsData - 從 API 取得的職缺資料列表
 */
function updateFrontend(cityName, jobsData) {
    const displayElement = document.getElementById('data-display');
    
    let htmlContent = `<h2>${cityName} 的最新職缺 (共 ${jobsData.length} 筆)</h2>`;
    
    if (jobsData.length === 0) {
        htmlContent += '<p>該地區目前沒有職缺資料。</p>';
    } else {
        htmlContent += '<ul>';
        
        jobsData.forEach(job => {
            // ⚠️ 假設您的職缺物件有 job_name 和 job_link 欄位，請根據您的 Schema 調整
            htmlContent += `
                <li>
                    <strong>${job.job_name || '職位名稱缺失'}</strong>
                    <br>
                    <a href="${job.job_link}" target="_blank">查看詳情</a>
                    <p>公司: ${job.company_name || 'N/A'}</p>
                </li>
            `;
        });
        
        htmlContent += '</ul>';
    }
    
    displayElement.innerHTML = htmlContent;
}

// -----------------------------------------------------------------------

/**
 * 負責呼叫 FastAPI 後端 (使用 fetch API)
 * @param {string} cityName - 地圖點擊傳入的城市名稱
 */
async function fetchCityData(cityName) {
    // 💡 解決 '臺'/'台' 匹配問題：將輸入的 '臺' 替換為 '台' 以匹配資料庫
    const normalizedCityName = cityName.replace('臺', '台'); 
    
    // 進行 URL 編碼以處理中文
    const city_name_encoded = encodeURIComponent(normalizedCityName);
    
    // 建構完整的 API 查詢 URL
    const url = `${API_BASE_URL}/api/jobs/city/${city_name_encoded}`;
    
    try {
        const response = await fetch(url);

        if (!response.ok) {
            // 如果 HTTP 狀態碼不是 2xx，則拋出錯誤
            throw new Error(`HTTP Error! Status: ${response.status}`);
        }

        // 解析 JSON 資料
        const data = await response.json();
        
        // 成功取得資料後，更新前端顯示 (顯示時使用原始名稱 臺北市)
        updateFrontend(cityName, data); 
        
    } catch (error) {
        // 處理網路錯誤或 API 錯誤
        console.error('FastAPI 提取資料時發生錯誤:', error);
        
        // 更新顯示，告知使用者錯誤
        const displayElement = document.getElementById('data-display');
        displayElement.innerHTML = `<h2>載入失敗: ${cityName}</h2><p>錯誤訊息: ${error.message}</p>`;
    }
}

// -----------------------------------------------------------------------

// C. 實作地圖點擊事件 (確保 DOM 載入完成後才執行)
document.addEventListener('DOMContentLoaded', () => {
    // 獲取所有具有 data-city 屬性的 SVG path 元素
    const cityPaths = document.querySelectorAll('path[data-city]');
    
    cityPaths.forEach(path => {
        path.addEventListener('click', (event) => {
            // 從 'data-city' 屬性中取得城市名稱
            const cityName = event.currentTarget.getAttribute('data-city');
            
            // 呼叫 API 函數
            fetchCityData(cityName);
        });
    });
});