// ==========================================
// ELECTRICITY BILL MANAGEMENT SYSTEM
// script.js
// ==========================================

document.addEventListener("DOMContentLoaded", () => {

    initializeTheme();
    initializeFadeAnimation();
    initializeForms();

});

// ==========================================
// Dark Mode
// ==========================================

function initializeTheme() {

    const button = document.getElementById("theme-toggle");

    if (!button) return;

    const savedTheme = localStorage.getItem("theme");

    if (savedTheme === "dark") {
        document.body.classList.add("dark");
        button.innerHTML = '<i class="fa-solid fa-sun"></i>';
    }

    button.addEventListener("click", () => {

        document.body.classList.toggle("dark");

        const dark = document.body.classList.contains("dark");

        localStorage.setItem(
            "theme",
            dark ? "dark" : "light"
        );

        button.innerHTML = dark
            ? '<i class="fa-solid fa-sun"></i>'
            : '<i class="fa-solid fa-moon"></i>';

    });

}

// ==========================================
// Loading Spinner
// ==========================================

function showLoader() {

    const loader = document.querySelector(".loader");

    if (loader) {

        loader.classList.add("show");

    }

}

function hideLoader() {

    const loader = document.querySelector(".loader");

    if (loader) {

        loader.classList.remove("show");

    }

}

// ==========================================
// Auto Loader on Forms
// ==========================================

function initializeForms() {

    const forms = document.querySelectorAll("form");

    forms.forEach(form => {

        form.addEventListener("submit", () => {

            showLoader();

        });

    });

}

// ==========================================
// Toast Notification
// ==========================================

function showToast(message, type = "success") {

    const toast = document.createElement("div");

    toast.className = `toast ${type}`;

    toast.innerText = message;

    document.body.appendChild(toast);

    setTimeout(() => {

        toast.classList.add("show");

    }, 100);

    setTimeout(() => {

        toast.classList.remove("show");

        setTimeout(() => {

            toast.remove();

        }, 300);

    }, 3000);

}

// ==========================================
// Sidebar
// ==========================================

function toggleSidebar() {

    const sidebar = document.querySelector(".sidebar");

    if (sidebar) {

        sidebar.classList.toggle("active");

    }

}

// ==========================================
// Print Bill
// ==========================================

function printBill() {

    window.print();

}

// ==========================================
// Smooth Scroll
// ==========================================

document.querySelectorAll('a[href^="#"]').forEach(anchor => {

    anchor.addEventListener("click", function(e) {

        e.preventDefault();

        const target = document.querySelector(
            this.getAttribute("href")
        );

        if (target) {

            target.scrollIntoView({

                behavior: "smooth"

            });

        }

    });

});

// ==========================================
// Fade Animation
// ==========================================

function initializeFadeAnimation() {

    const elements = document.querySelectorAll(

        ".glass-card, .feature-card, .stat-card"

    );

    elements.forEach(element => {

        element.classList.add("fade-in");

    });

}

// ==========================================
// Hide Loader After Page Loads
// ==========================================

window.addEventListener("load", () => {

    hideLoader();

});