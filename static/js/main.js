
document.addEventListener("DOMContentLoaded", function () {

    // Smooth scrolling for internal anchors
    document.querySelectorAll('a[href^="#"]').forEach(function (link) {
        link.addEventListener("click", function (event) {
            const targetId = this.getAttribute("href");

            if (targetId.length > 1) {
                const target = document.querySelector(targetId);

                if (target) {
                    event.preventDefault();
                    target.scrollIntoView({
                        behavior: "smooth",
                        block: "start"
                    });
                }
            }
        });
    });


    // Close mobile navigation after selecting a link
    const navbar = document.getElementById("mainNavbar");

    if (navbar) {
        navbar.querySelectorAll(".nav-link").forEach(function (link) {
            link.addEventListener("click", function () {
                if (window.innerWidth < 992) {
                    const collapse = bootstrap.Collapse.getInstance(navbar);

                    if (collapse) {
                        collapse.hide();
                    }
                }
            });
        });
    }


    // Automatically dismiss flash messages
    document.querySelectorAll(".alert").forEach(function (alert) {
        setTimeout(function () {
            if (alert && alert.parentNode) {
                bootstrap.Alert.getOrCreateInstance(alert).close();
            }
        }, 6000);
    });


    // Booking form validation
    const bookingForm = document.getElementById("bookingForm");

    if (bookingForm) {
        bookingForm.addEventListener("submit", function (event) {

            if (!bookingForm.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }

            bookingForm.classList.add("was-validated");
        });
    }


    // Current year
    document.querySelectorAll(".current-year").forEach(function (element) {
        element.textContent = new Date().getFullYear();
    });

});
