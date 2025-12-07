const API_BASE_URL = 'http://127.0.0.1:8000';

// 負責在頁面上顯示職缺資料
function displayJobs(titleText, jobsData) {
    const container = document.getElementById('job-list-container');
    
    // 修正：標題從參數中獲取
    let htmlContent = `<h1>${titleText} (${jobsData.length} 筆)</h1>`;
    
    if (jobsData.length > 0) {
        jobsData.forEach(job => {
            // JobResponse Pydantic Schema 欄位名稱是 title, company, job_link
            htmlContent += `
                <div class="job-item">
                    <strong>${job.title || '職位名稱缺失'}</strong>
                    <p>公司: ${job.company || 'N/A'}</p>
                    <a href="${job.job_link || '#'}" target="_blank">查看詳情</a>
                </div>
            `;
        });
    } else {
        htmlContent += '<p>目前沒有找到相關職缺資料。</p>';
    }
    
    container.innerHTML = htmlContent;
}

// 負責從 URL 參數讀取並呼叫對應 API 的主邏輯
async function loadJobs() {
    const urlParams = new URLSearchParams(window.location.search);
    const city = urlParams.get('city');         // 接收地圖點擊的城市參數 (e.g., 臺北市)
    const searchKeyword = urlParams.get('search'); // 接收搜尋欄位跳轉的關鍵字參數 (e.g., 資料工程師)

    let endpoint = '';
    let titleText = '';

    if (city) {
        // ========== 情況一：來自地圖點擊 (City API) ==========
        // 💡 解決 '臺'/'台' 匹配問題：使用 '台' 查詢資料庫
        const normalizedCityName = city.replace('臺', '台'); 
        const city_name_encoded_for_api = encodeURIComponent(normalizedCityName);
        
        endpoint = `${API_BASE_URL}/api/jobs/city/${city_name_encoded_for_api}`;
        titleText = `${city} 的最新職缺`;
    } else if (searchKeyword) {
        // ========== 情況二：來自搜尋欄位 (Search API) ==========
        const encodedKeyword = encodeURIComponent(searchKeyword);
        
        endpoint = `${API_BASE_URL}/api/jobs/search?keyword=${encodedKeyword}`;
        titleText = `與「${searchKeyword}」相關的職缺`;
    } else {
        // 錯誤處理：如果沒有任何參數
        document.getElementById('job-list-container').innerHTML = '<h2>請在首頁地圖上點擊城市或使用搜尋欄位查詢職缺。</h2>';
        // 額外提醒：如果您在 job_list.html 裡有一個 id="job-list-title" 的標題，也需要更新
        // document.getElementById('job-list-title').textContent = "職缺列表"; 
        return;
    }

    // ========== 共同的 API 呼叫邏輯 ==========
    try {
        const response = await fetch(endpoint);

        if (!response.ok) {
             throw new Error(`HTTP Error! Status: ${response.status}`);
        }
        
        const data = await response.json();
        
        // 使用動態生成的 titleText 顯示資料
        displayJobs(titleText, data);
        
    } catch (error) {
        console.error('API 提取資料時發生錯誤:', error);
        document.getElementById('job-list-container').innerHTML = `
            <h1>載入職缺失敗。</h1>
            <p>無法連線到伺服器或 API 錯誤。錯誤訊息: ${error.message}</p>
        `;
    }
}

// 頁面載入時的主邏輯
document.addEventListener('DOMContentLoaded', loadJobs);