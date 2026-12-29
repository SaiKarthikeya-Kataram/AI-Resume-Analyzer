
const menuButton = document.getElementById("mobile-menu-toggle");

const mobileNavigation = document.getElementById("mobile-navigation");

if (menuButton && mobileNavigation) {

    document.documentElement.classList.add("js-enabled");

    menuButton.addEventListener("click", function () {

        const isOpen = mobileNavigation.classList.toggle("open");

        menuButton.classList.toggle("active", isOpen);

        menuButton.setAttribute("aria-expanded", String(isOpen));

    });

    document.addEventListener("keydown", function (event) {

        if (event.key === "Escape" &&
            mobileNavigation.classList.contains("open")) {

            mobileNavigation.classList.remove("open");

            menuButton.classList.remove("active");

            menuButton.setAttribute("aria-expanded", "false");

            menuButton.focus();

        }

    });

}
