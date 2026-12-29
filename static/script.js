const seats = document.querySelectorAll(".seat");
const ticketPrice = 300;

seats.forEach(function(seat) {
    seat.addEventListener("click", function() {
        
        // click again to deselect a seat
        seat.classList.toggle("selected");

        const selected = document.querySelectorAll(".seat.selected");

        // save seat names for display and IDs for the database
        let seatNames = [];

        let seatIds = [];

        selected.forEach(function(selectedSeat) {
            seatNames.push(selectedSeat.textContent.trim());
            seatIds.push(selectedSeat.dataset.id);
        });

        document.getElementById("seat-ids").value = seatIds.join(",");

        document.getElementById("selected-seats").textContent =
            seatNames.length > 0 ? seatNames.join(", ") : "None";
        
        // calculate the total price
        document.getElementById("total-price").textContent =
            selected.length * ticketPrice;

    });
});