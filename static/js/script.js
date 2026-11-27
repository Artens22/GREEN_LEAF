// Раскрытие состава напитков

const detailButtons = document.querySelectorAll(".details-button");

detailButtons.forEach(button => {

    button.addEventListener("click", () => {

        const details = button.nextElementSibling;

        details.classList.toggle("active");

        if (details.classList.contains("active")) {
            button.textContent = "Скрыть ↑";
        } else {
            button.textContent = "Состав ↓";
        }

    });

});
// Боковое меню

const menuToggle = document.getElementById("menuToggle");
const menuClose = document.getElementById("menuClose");
const navigation = document.getElementById("navigation");

// Открытие меню

menuToggle.addEventListener("click", () => {
    navigation.classList.add("active");
});

// Закрытие меню

menuClose.addEventListener("click", () => {
    navigation.classList.remove("active");
});

// Закрытие после перехода к разделу

const navigationLinks = navigation.querySelectorAll("a");

navigationLinks.forEach(link => {
    link.addEventListener("click", () => {
        navigation.classList.remove("active");
    });
});