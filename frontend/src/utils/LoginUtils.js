// src/utils/LoginUtils.js

/**
 * 檢查 URL 中是否有登入成功的參數 (token, name, status)
 * @returns {object} 包含 token, name, status 的物件
 */
export function getUrlParams() {
    const params = new URLSearchParams(window.location.search);
    const token = params.get('token');
    const name = params.get('name');
    const status = params.get('login_status');

    const isSuccess = status === "success" && !!token;

    // 登入成功後，清除 URL 中的參數，保持網址乾淨
    if (token && status === 'success') {
        window.history.replaceState({}, document.title, window.location.pathname);
    }
    
    return { token, name, status, isSuccess }; // 回傳登入結果給 HomePage 使用
}