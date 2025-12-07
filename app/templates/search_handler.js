function displaySearchResults(jobsData) {
    const container = document.getElementById('search-results-container');
    let htmlContent = `<h2>搜尋結果 (${jobsData.length} 筆)</h2>`;

    if (jobsData.length === 0) {
        htmlContent += '<p>找不到符合條件的職缺。</p>';
    } else {
        jobsData.forEach(job => {
            // 這裡的鍵名 (title, company, job_link) 必須與API 回應一致
            // 請根據您在修復職缺列表時確定的正確鍵名填寫
            const jobTitle = job.title || job.job_name || '職位名稱缺失'; 
            const companyName = job.company || job.company_name || 'N/A';
            const jobLink = job.job_url || job.job_link || '#';

            htmlContent += `
                <div class="job-item">
                    <strong>${jobTitle}</strong>
                    <p>公司: ${companyName}</p>
                    <a href="${jobLink}" target="_blank">查看詳情</a>
                </div>
            `;
        });
    }
    container.innerHTML = htmlContent;
}

function navigateToJobList(keyword) {
    const encodedKeyword = encodeURIComponent(keyword);
    // 這裡我們將關鍵字傳遞給 job_list.html，使用 search 參數
    const newPageURL = `job_list.html?search=${encodedKeyword}`; 
    window.location.href = newPageURL;
}


async function handleSearch() {
    const inputElement = document.getElementById('search-input');
    const keyword = inputElement.value.trim();

    if (keyword === "") {
        alert('請輸入搜尋關鍵字。'); // 提示使用者輸入
        return;
    }
    navigateToJobList(keyword);
}


document.addEventListener('DOMContentLoaded', () => {
    const searchButton = document.getElementById('search-button');
    const searchInput = document.getElementById('search-input');
    
    //關鍵：確認 ID 是否匹配
    if (searchButton && searchInput) {
        searchButton.addEventListener('click', handleSearch);
        searchInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                handleSearch();
            }
        });
        console.log("✅ 搜尋事件綁定成功！"); // 加入這個檢查點
    } else {
        console.error("❌ 錯誤：找不到搜尋按鈕或輸入框的 ID，跳轉失敗。");
    }
});