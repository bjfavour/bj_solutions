console.log("products.js loaded");


const API_BASE = "http://localhost:8000/api/accounts";
const COMMISSION_API = "http://localhost:8000/api/my-commissions/";
const CASHOUT_HISTORY_API = "http://localhost:8000/api/cashout/";
const MARKETING_API = "http://localhost:8000/api/marketing/materials";
const token = localStorage.getItem("access");

if (!token) {
  window.location.href = "login.html";
}

document.addEventListener("DOMContentLoaded", () => {
  loadDashboard();
  loadCashoutHistory();
  loadMarketingMaterials();
});

// Load Full Dashboard
async function loadDashboard() {
  await Promise.all([
    loadProfile(),
    loadBankDetails(),
    loadCommissionChart()
  ]);
}

// Load Profile Info
async function loadProfile() {
  try {
    const res = await fetch(`${API_BASE}/profile/`, {
      headers: { Authorization: `Bearer ${token}` }
    });

    if (!res.ok) throw new Error("Unauthorized");

    const profile = await res.json();
    document.getElementById("affiliateName").innerText = profile.username;
    document.getElementById("updateName").value = profile.username || "";
    document.getElementById("updateEmail").value = profile.email || "";
    document.getElementById("profile-image").src = profile.profile_picture || "https://via.placeholder.com/120";
  } catch (error) {
    console.error("Profile load failed:", error);
    alert("Could not load profile.");
  }
}

// Load Bank Details
async function loadBankDetails() {
  try {
    const res = await fetch(`${API_BASE}/bank-details/`, {
      headers: { Authorization: `Bearer ${token}` }
    });

    if (res.ok) {
      const data = await res.json();
      document.getElementById("bankName").value = data.bank_name || "";
      document.getElementById("accountNumber").value = data.account_number || "";
      document.getElementById("accountName").value = data.account_name || "";
    }
  } catch (error) {
    console.error("Bank details error:", error);
  }
}

// Load Commissions and Chart
async function loadCommissionChart() {
  try {
    const res = await fetch(COMMISSION_API, {
      headers: { Authorization: `Bearer ${token}` }
    });

    if (!res.ok) throw new Error("Commissions fetch failed");

    const data = await res.json();
    const chartLabels = data.commissions.map(item => item.product_name);
    const chartData = data.commissions.map(item => parseFloat(item.amount_earned));

    new Chart(document.getElementById("commissionChart").getContext("2d"), {
      type: "bar",
      data: {
        labels: chartLabels,
        datasets: [{
          label: "Commissions Earned (₦)",
          data: chartData,
          backgroundColor: "#007bff"
        }]
      },
      options: {
        responsive: true,
        plugins: {
          legend: { display: true },
          tooltip: {
            callbacks: {
              label: context => `₦${context.parsed.y.toLocaleString()}`
            }
          }
        }
      }
    });

  } catch (error) {
    console.error("Commission load error:", error);
  }
}

// Load Cashout History
async function loadCashoutHistory() {
  try {
    const res = await fetch(CASHOUT_HISTORY_API, {
      headers: { Authorization: `Bearer ${token}` }
    });

    const data = await res.json();
    const total = data.total_cashout || 0;
    const history = data.history || [];

    document.getElementById("totalCashout").innerText = parseFloat(total).toLocaleString();
    const table = document.getElementById("cashoutTableBody");
    table.innerHTML = "";

    if (history.length === 0) {
      table.innerHTML = `<tr><td colspan="5" class="text-center">No cashout history found.</td></tr>`;
      return;
    }

    history.forEach(item => {
      const row = document.createElement("tr");
      row.innerHTML = `
        <td>₦${parseFloat(item.requested_amount).toLocaleString()}</td>
        <td>₦${parseFloat(item.fee).toLocaleString()}</td>
        <td>₦${parseFloat(item.final_amount).toLocaleString()}</td>
        <td>${new Date(item.created_at).toLocaleDateString()}</td>
        <td>${item.approved ? "Approved" : item.rejected ? "Rejected" : "Pending"}</td>
      `;
      table.appendChild(row);
    });
  } catch (error) {
    console.error("Cashout error:", error);
    alert("Failed to load cashout history.");
  }
}

// Load Marketing Materials
async function loadMarketingMaterials() {
  try {
    const res = await fetch(MARKETING_API, {
      headers: { Authorization: `Bearer ${token}` }
    });

    if (!res.ok) throw new Error("Marketing fetch failed");

    const materials = await res.json();
    const videoList = document.getElementById("videoList");
    const pictureList = document.getElementById("pictureList");

    videoList.innerHTML = "";
    pictureList.innerHTML = "";

    materials.forEach(item => {
      const ext = item.file.split(".").pop().toLowerCase();

      if (["mp4", "mov", "avi"].includes(ext)) {
        videoList.innerHTML += `
          <div class="mb-2">
            <video width="100%" height="240" controls>
              <source src="${item.file}" type="video/${ext}">
              Your browser does not support the video tag.
            </video>
            <a href="${item.file}" download class="btn btn-sm btn-outline-primary mt-1">Download Video</a>
          </div>`;
      } else if (["jpg", "jpeg", "png", "gif", "webp"].includes(ext)) {
        pictureList.innerHTML += `
          <div class="mb-2">
            <img src="${item.file}" alt="Marketing Material" width="100%" class="mb-1"/>
            <a href="${item.file}" download class="btn btn-sm btn-outline-success">Download Image</a>
          </div>`;
      }
    });
  } catch (error) {
    console.error("Marketing material error:", error);
    alert("Could not load marketing materials.");
  }
}

// Update Profile and Bank
async function updateProfile() {
  const username = document.getElementById("updateName").value.trim();
  const email = document.getElementById("updateEmail").value.trim();
  const bank_name = document.getElementById("bankName").value.trim();
  const account_number = document.getElementById("accountNumber").value.trim();
  const account_name = document.getElementById("accountName").value.trim();
  const profilePic = document.getElementById("uploadPic").files[0];

  try {
    const formData = new FormData();
    formData.append("username", username);
    formData.append("email", email);
    if (profilePic) formData.append("profile_picture", profilePic);

    const profileRes = await fetch(`${API_BASE}/profile/`, {
      method: "PUT",
      headers: { Authorization: `Bearer ${token}` },
      body: formData
    });

    if (!profileRes.ok) throw new Error("Profile update failed");

    const updated = await profileRes.json();
    if (updated.profile_picture) {
      document.getElementById("profile-image").src = updated.profile_picture;
    }

    const bankCheck = await fetch(`${API_BASE}/bank-details/`, {
      headers: { Authorization: `Bearer ${token}` }
    });

    const method = bankCheck.status === 404 ? "POST" : "PUT";

    const bankRes = await fetch(`${API_BASE}/bank-details/`, {
      method,
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`
      },
      body: JSON.stringify({
        bank_name,
        account_number,
        account_name
      })
    });

    if (!bankRes.ok) throw new Error("Bank details update failed");

    alert("Profile and bank details updated!");
  } catch (error) {
    console.error("Update error:", error);
    alert("Update failed: " + error.message);
  }
}

// Logout
function logout() {
  localStorage.removeItem("access");
  window.location.href = "login.html";
}
