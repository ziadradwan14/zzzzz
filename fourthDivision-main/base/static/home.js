// ============================================================
//  Semple Block — home.js  (v2 — Premium Design)
// ============================================================

function showToast(msg, type = "ok") {
    const t = document.getElementById("toast");
    t.textContent = msg;
    t.className = type === "err" ? "show err" : "show";
    setTimeout(() => { t.className = ""; }, 3200);
}

async function updateBalance() {
    try {
        const res = await fetch("/api/wallet");
        if (!res.ok) return;
        const data = await res.json();
        const bal = parseFloat(data.Balance).toFixed(4);
        const blk = data.Len;
        ["tickerBal","statBal"].forEach(id => {
            const el = document.getElementById(id);
            if (el) el.textContent = bal;
        });
        ["tickerBlocks","statBlocks"].forEach(id => {
            const el = document.getElementById(id);
            if (el) el.textContent = blk;
        });
    } catch (e) { console.error("balance:", e); }
}

document.addEventListener("DOMContentLoaded", () => {

    updateBalance();
    setInterval(updateBalance, 5000);

    // ── Send button ──
    const btn = document.getElementById("btn");
    btn.addEventListener("click", async () => {
        const ToAddress = document.getElementById("to-address").value.trim();
        const Amount    = document.getElementById("amount").value;

        if (!ToAddress) { showToast("أدخل عنوان المستلم", "err"); return; }
        if (!Amount || Amount <= 0) { showToast("أدخل مبلغاً صحيحاً", "err"); return; }

        btn.disabled = true;
        btn.innerHTML = `<span>جاري المعالجة...</span>`;

        try {
            const res = await fetch("/api/newtransaction", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ ToAddress, Amount })
            });
            if (res.ok) {
                document.getElementById("to-address").value = "";
                document.getElementById("amount").value = "";
                showToast("✓ تمت العملية بنجاح");
                updateBalance();
            } else {
                const msg = await res.json();
                showToast(msg.error || "حدث خطأ", "err");
            }
        } catch {
            showToast("فشل الاتصال بالشبكة", "err");
        } finally {
            btn.disabled = false;
            btn.innerHTML = `<svg width="16" height="16" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8"/></svg> إرسال الآن`;
        }
    });
});

// ── Wallet Modal ──
const walletModal      = document.getElementById("walletModal");
const connectWalletBtn = document.getElementById("connectWalletBtn");

connectWalletBtn.addEventListener("click", () => {
    if (connectWalletBtn.classList.contains("connected")) {
        disconnectWallet();
    } else {
        walletModal.classList.add("open");
    }
});
walletModal.addEventListener("click", e => { if (e.target === walletModal) closeModal(); });

function closeModal() { walletModal.classList.remove("open"); }

function connectWallet(name) {
    closeModal();
    document.getElementById("walletBtnText").textContent = "جاري الربط...";
    setTimeout(() => {
        connectWalletBtn.classList.add("connected");
        connectWalletBtn.innerHTML = `<div class="live-dot"></div><span id="walletBtnText">${name} مرتبط</span>`;
        showToast(`✓ تم ربط ${name} بنجاح`);
    }, 1100);
}

function disconnectWallet() {
    connectWalletBtn.classList.remove("connected");
    connectWalletBtn.innerHTML = `
        <svg class="ico" fill="none" stroke="currentColor" viewBox="0 0 24 24" style="width:16px;height:16px">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2"
                  d="M3 10h18M7 15h1m4 0h1m-7 4h12a3 3 0 003-3V8a3 3 0 00-3-3H6a3 3 0 00-3 3v8a3 3 0 003 3z"/>
        </svg>
        <span id="walletBtnText">ربط المحفظة</span>`;
    showToast("تم فصل المحفظة");
}
