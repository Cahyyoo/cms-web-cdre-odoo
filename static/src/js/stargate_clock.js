"use strict";

document.addEventListener("DOMContentLoaded", function () {
    var formatter = new Intl.DateTimeFormat("id-ID", {
        weekday: "long",
        day: "numeric",
        month: "long",
        year: "numeric",
        hour: "2-digit",
        minute: "2-digit",
        second: "2-digit",
    });

    function tick() {
        var text = formatter.format(new Date());
        document.querySelectorAll("[data-stargate-clock]").forEach(function (el) {
            el.textContent = text;
        });
    }

    tick();
    setInterval(tick, 1000);
});
