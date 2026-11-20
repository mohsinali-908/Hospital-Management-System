document.addEventListener("DOMContentLoaded", function () {

    console.log("Hospital Management System loaded successfully.");

});


function confirmDelete(type) {

    let message = "";

    if (type === "patient") {

        message = "Are you sure you want to delete this patient?";

    }

    else if (type === "doctor") {

        message = "Are you sure you want to delete this doctor?";

    }

    else if (type === "appointment") {

        message = "Are you sure you want to delete this appointment?";

    }

    return confirm(message);

}