// Menunggu halaman selesai dimuat
document.addEventListener("DOMContentLoaded", function () {

    console.log("Portfolio Website berhasil dimuat!");

    // Efek navbar ketika halaman di-scroll
    const navbar = document.querySelector(".navbar");

    window.addEventListener("scroll", function () {
        if (window.scrollY > 50) {
            navbar.classList.add("scrolled");
        } else {
            navbar.classList.remove("scrolled");
        }
    });

    // Animasi muncul ketika section terlihat
    const sections = document.querySelectorAll(".section");

    const observer = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
            if (entry.isIntersecting) {
                entry.target.classList.add("show");
            }
        });
    }, {
        threshold: 0.15
    });

    sections.forEach(function (section) {
        observer.observe(section);
    });

    // Mengambil data cuaca dari Open-Meteo
    const weatherInfo = document.getElementById("weather-info");
    const temperature = document.getElementById("temperature");

    if (weatherInfo && temperature) {
        fetch("https://api.open-meteo.com/v1/forecast?latitude=-7.8014&longitude=110.3647&current_weather=true&timezone=Asia%2FBangkok")
            .then(response => {
                if (!response.ok) {
                    throw new Error("Gagal mengambil data cuaca");
                }
                return response.json();
            })
            .then(data => {
                const weather = data.current_weather;

                // Menampilkan suhu
                temperature.textContent = weather.temperature;

                // Menampilkan kecepatan angin
                weatherInfo.textContent =
                    "Kecepatan angin: " + weather.windspeed + " km/jam";
            })
            .catch(error => {
                temperature.textContent = "--";
                weatherInfo.textContent =
                    "Informasi cuaca tidak dapat dimuat.";

                console.error(error);
            });
    }

});
