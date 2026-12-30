function bookVehicle(vehicle) {
    window.location.href = "/book/" + encodeURIComponent(vehicle);
}

document.addEventListener("DOMContentLoaded", function () {
    console.log("Welcome to Rentigo!");
});
document.addEventListener("DOMContentLoaded", function () {
    const search = document.getElementById("vehicleSearch");
    const type = document.getElementById("vehicleType");
    const price = document.getElementById("priceFilter");

    if (!search || !type || !price) return;

    function filterVehicles() {
        const query = search.value.toLowerCase();
        const selectedType = type.value;
        const maxPrice = price.value;

        document.querySelectorAll(".vehicle-card").forEach(card => {
            const name = card.dataset.name || "";
            const cost = Number(card.dataset.price || 0);

            const matchesSearch = name.includes(query);
            const matchesType = selectedType === "all" || (selectedType === "car" ? name.includes("car") || name.includes("sedan") : name.includes(selectedType));
            const matchesPrice = maxPrice === "all" || cost < Number(maxPrice);

            card.style.display = matchesSearch && matchesType && matchesPrice ? "" : "none";
        });
    }

    search.addEventListener("input", filterVehicles);
    type.addEventListener("change", filterVehicles);
    price.addEventListener("change", filterVehicles);
});

