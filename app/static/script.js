let currentResult = null;


// Show / Hide API Key

function toggleApiKeyVisibility() {
    const apiKeyInput = document.getElementById("apiKey");
    const toggleButton = document.getElementById("toggleApiKey");

    if (apiKeyInput.type === "password") {
        apiKeyInput.type = "text";
        toggleButton.textContent = "مخفی";
    } else {
        apiKeyInput.type = "password";
        toggleButton.textContent = "نمایش";
    }
}


// Extract Product Information

async function extractProduct() {

    const comment = document.getElementById("comment").value.trim();
    const apiKey = document.getElementById("apiKey").value.trim();

    const button = document.getElementById("extractBtn");
    const status = document.getElementById("status");
    const resultSection = document.getElementById("resultSection");

    status.className = "status";

    if (!apiKey) {
        status.textContent = "لطفاً Gemini API Key را وارد کنید.";
        status.classList.add("error");
        return;
    }

    if (!comment) {
        status.textContent = "لطفاً توضیحات محصول را وارد کنید.";
        status.classList.add("error");
        return;
    }

    button.disabled = true;
    button.innerHTML = "<span>در حال استخراج...</span>";

    status.textContent = "در حال پردازش اطلاعات محصول...";
    resultSection.classList.add("hidden");

    currentResult = null;

    try {

        const response = await fetch("/api/extract", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                comment: comment,
                api_key: apiKey
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Extraction failed");
        }

        currentResult = data;

        displayResult(data.extracted_info);

        resultSection.classList.remove("hidden");

        status.textContent = "اطلاعات با موفقیت استخراج شد.";
        status.classList.add("success");

    } catch (error) {

        status.textContent = "خطا: " + error.message;
        status.classList.add("error");

    } finally {

        button.disabled = false;
        button.innerHTML = "<span>استخراج اطلاعات</span><span class='button-arrow'>←</span>";

    }
}


// Display Extracted Information

function displayResult(info) {

    document.getElementById("productName").textContent =
        info.product_name ?? "نامشخص";

    document.getElementById("category").textContent =
        info.category ?? "نامشخص";

    const specifications = document.getElementById("specifications");

    specifications.innerHTML = "";

    (info.specifications || []).forEach(spec => {

        const li = document.createElement("li");
        li.textContent = spec;

        specifications.appendChild(li);

    });

    const priceElement = document.getElementById("price");

    if (info.price === null || info.price === undefined) {

        priceElement.textContent = "نامشخص";

    } else if (Array.isArray(info.price)) {

        priceElement.textContent = info.price
            .map(value => value.toLocaleString("en-US"))
            .join(" تا ");

    } else {

        priceElement.textContent =
            info.price.toLocaleString("en-US");

    }
}


// Download JSON File

function downloadJSON() {

    if (!currentResult) {
        return;
    }

    const jsonString = JSON.stringify(
        currentResult,
        null,
        4
    );

    const blob = new Blob(
        [jsonString],
        { type: "application/json;charset=utf-8" }
    );

    const url = URL.createObjectURL(blob);

    const link = document.createElement("a");

    link.href = url;
    link.download = "extracted_product.json";

    document.body.appendChild(link);
    link.click();
    link.remove();

    URL.revokeObjectURL(url);
}