// A. 設置 API 基礎 URL
// 這是您的 FastAPI 服務的根地址
const API_BASE_URL = 'http://127.0.0.1:8000'; 

// -----------------------------------------------------------------------

/**
 * 負責將取得的職缺資料顯示在網頁上
 * @param {string} cityName - 原始的城市名稱 (例如 臺北市)
 * @param {Array<Object>} jobsData - 從 API 取得的職缺資料列表

/**
 * 負責呼叫 FastAPI 後端 (使用 fetch API)
 * @param {string} cityName - 地圖點擊傳入的城市名稱
 */

async function fetchCityData(cityName) {
    const city_name_encoded = encodeURIComponent(cityName);
    const newPageURL = `job_list.html?city=${city_name_encoded}`;
    window.location.href = newPageURL;
}

// -----------------------------------------------------------------------

// C. 實作地圖點擊事件 (確保 DOM 載入完成後才執行)
document.addEventListener('DOMContentLoaded', () => {
    // 獲取整個 SVG 容器 (假設這是 SVG 的根元素)
    const svgMap = document.querySelector('svg'); 
    
    if (!svgMap) {
        console.error("錯誤：找不到 SVG 地圖容器！");
        return; 
    }

    // 🚨 將點擊事件綁定到 SVG 根元素，處理所有點擊 🚨
    svgMap.addEventListener('click', (event) => {
        // event.target 是實際被點擊的元素
        let targetElement = event.target;
        
        // 向上遍歷父元素，直到找到帶有 data-city 屬性的元素 (這是解決層次問題的關鍵)
        while (targetElement && !targetElement.getAttribute('data-city') && targetElement.tagName !== 'svg') {
            targetElement = targetElement.parentNode;
        }

        const cityName = targetElement.getAttribute('data-city');
        
        if (cityName) {
            // 檢查點：確認點擊被觸發
            console.log(`✅ 點擊目標確認: ${cityName}，執行跳轉...`); 
            
            // 呼叫導航函數
            fetchCityData(cityName);
        } else {
            // 如果點擊到地圖邊緣或沒有 data-city 的元素，則不動作
            console.log("點擊了非縣市區域或背景，無操作。");
        }
    });

    console.log("地圖事件綁定腳本已啟動，事件已綁定到 SVG 根元素上。");
});