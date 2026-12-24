// お気に入り一覧画面のハートボタンの処理
// 登録: POST /api/favorites/<shop_id>　解除: DELETE /api/favorites/<shop_id>

const errorMessage = document.getElementById("error-message");

async function toggleFavorite(button) {
    // aria-pressed が "true" なら登録中なので解除、それ以外は登録する
    const method = button.getAttribute("aria-pressed") === "true" ? "DELETE" : "POST";

    button.disabled = true; // 通信中の連打を防ぐ
    errorMessage.hidden = true;
    try {
        const response = await fetch(`/api/favorites/${button.dataset.shopId}`, { method });
        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }
        // サーバーから返された状態をハートの表示に反映する
        // 押し間違えても戻せるように、解除した店舗は再読み込みまで一覧に残す
        const result = await response.json();
        button.setAttribute("aria-pressed", String(result.is_favorite));
        button.textContent = result.is_favorite ? "♥" : "♡";
    } catch (error) {
        console.error(error);
        errorMessage.textContent = "お気に入りを変更できませんでした。もう一度お試しください。";
        errorMessage.hidden = false;
    } finally {
        button.disabled = false;
    }
}

document.querySelectorAll(".favorite-button").forEach((button) => {
    button.addEventListener("click", () => toggleFavorite(button));
});
