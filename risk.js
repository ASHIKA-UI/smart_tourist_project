const data = {
    Chennai: ["Marina Beach", "Mahabalipuram"],
    Coimbatore: ["Valparai", "Marudhamalai"],
    Madurai: ["Meenakshi Temple"],
    Salem: ["Yercaud"],
    Tirunelveli: ["Courtallam"],
    Nilgiris: ["Ooty"],
    Kanyakumari: ["Vivekananda Rock"]
};

const districtSelect = document.getElementById("districtSelect");
const placeSelect = document.getElementById("placeSelect");
const result = document.getElementById("riskResult");

// load districts
Object.keys(data).forEach(d => {
    const option = document.createElement("option");
    option.value = d;
    option.textContent = d;
    districtSelect.appendChild(option);
});

function loadPlaces() {
    placeSelect.innerHTML = '<option value="">Select Place</option>';
    const district = districtSelect.value;

    if (district) {
        data[district].forEach(p => {
            const option = document.createElement("option");
            option.value = p;
            option.textContent = p;
            placeSelect.appendChild(option);
        });
    }
}

function predictRisk() {
    const risks = ["LOW", "MEDIUM", "HIGH"];
    const risk = risks[Math.floor(Math.random() * risks.length)];

    let color =
        risk === "LOW" ? "green" :
        risk === "MEDIUM" ? "orange" : "red";

    result.innerHTML = `
        <h3 style="color:${color}">
            Risk Level: ${risk}
        </h3>
    `;
}

