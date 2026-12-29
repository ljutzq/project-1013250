const seats = document.querySelectorAll(".seat");
const ticketPrice = 300;

seats.forEach(function(seat) {
    seat.addEventListener("click", function() {

        seat.classList.toggle("selected");

        const selected = document.querySelectorAll(".seat.selected");

        let seatNames = [];

        let seatIds = [];

        selected.forEach(function(selectedSeat) {
            seatNames.push(selectedSeat.textContent.trim());
            seatIds.push(selectedSeat.dataset.id);
        });

        document.getElementById("seat-ids").value = seatIds.join(",")

        document.getElementById("selected-seats").textContent =
            seatNames.length > 0 ? seatNames.join(", ") : "None";

        document.getElementById("total-price").textContent =
            selected.length * ticketPrice;

    });
});