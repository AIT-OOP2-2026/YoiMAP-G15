// 検索条件の指定・API取得・再検索復元
function getFormSearchConditions() {
  const area = document.getElementById("area-input")?.value.trim() ?? "";
  const shop_type = document.querySelector('input[name="shop_type"]:checked')?.value ?? "all";
  const alcohol_type = document.querySelector('input[name="alcohol_type"]:checked')?.value ?? "all";
  return { area, shop_type, alcohol_type };
}

function applyQueryConditions() {
  const params = new URLSearchParams(window.location.search);
  const area = params.get("area");
  const shopType = params.get("shop_type");
  const alcoholType = params.get("alcohol_type");

  if (area !== null) document.getElementById("area-input").value = area;
  if (shopType) {
    const el = document.querySelector(`input[name="shop_type"][value="${shopType}"]`);
    if (el) el.checked = true;
  }
  if (alcoholType) {
    const el = document.querySelector(`input[name="alcohol_type"][value="${alcoholType}"]`);
    if (el) el.checked = true;
  }
  return Boolean(area || shopType || alcoholType);
}

function renderSearchResults(search_results) {
  const listEl = document.getElementById("search-results");
  listEl.innerHTML = "";

  for (const shop of search_results) {
    const li = document.createElement("li");
    li.className = "result-card";
    const typeLabel = shop.shop_type === "bar" ? "バー" : "居酒屋";
    const sourceLabel = shop.source === "local" ? "独自登録" : "Google";
    const detailQuery = shop.shop_id
      ? `/detail?shop_id=${encodeURIComponent(shop.shop_id)}`
      : `/detail?google_place_id=${encodeURIComponent(shop.google_place_id ?? "")}`;

    li.innerHTML = `
      <strong>${shop.shop_name}</strong>（${typeLabel} / ${sourceLabel}）<br />
      <span>${shop.address || "住所未取得"}</span><br />
      <a href="${detailQuery}">詳細を見る</a>
    `;
    listEl.appendChild(li);
  }
}

async function search_shops(search_conditions = getFormSearchConditions()) {
  const statusEl = document.getElementById("search-status");
  statusEl.textContent = "検索中...";

  const res = await fetch("/api/shops/search", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ search_conditions }),
  });
  if (!res.ok) {
    statusEl.textContent = `検索に失敗しました（HTTP ${res.status}）`;
    return [];
  }

  const data = await res.json();
  const search_results = data.search_results ?? [];

  sessionStorage.setItem("search_conditions", JSON.stringify(data.search_conditions ?? search_conditions));
  sessionStorage.setItem("search_results", JSON.stringify(search_results));
  if (data.center) {
    sessionStorage.setItem("search_center", JSON.stringify(data.center));
  }

  renderSearchResults(search_results);
  statusEl.textContent = data.warning
    ? `${search_results.length}件ヒット（${data.warning}）`
    : `${search_results.length}件ヒットしました。`;

  if (typeof save_search_history === "function") {
    try {
      await save_search_history(data.search_conditions ?? search_conditions);
    } catch (_) {
      // 履歴API未統合時は無視
    }
  }
  return search_results;
}

document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("search-form");
  const resetBtn = document.getElementById("reset-btn");
  const showMapBtn = document.getElementById("show-map-btn");

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    await search_shops(getFormSearchConditions());
  });

  resetBtn.addEventListener("click", () => {
    form.reset();
    document.getElementById("search-results").innerHTML = "";
    document.getElementById("search-status").textContent = "検索条件をリセットしました。";
  });

  showMapBtn.addEventListener("click", () => {
    window.location.href = "/";
  });

  if (applyQueryConditions()) {
    search_shops(getFormSearchConditions());
  }
});