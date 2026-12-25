"use strict";

const form = document.querySelector("#practice");
const picker = document.querySelector("#source-picker");

function element(tag, text, className) {
    const item = document.createElement(tag);
    if (text !== undefined) item.textContent = text;
    if (className) item.className = className;
    return item;
}

function normalize(value) {
    return value.trim().toLowerCase().replace(/^\$\s*/, "").replace(/(\d),(?=\d{3}\b)/g, "$1");
}

function showResult(container, data, prediction) {
    const summary = element("div", undefined, "result-summary");
    summary.append(element("span", data.label), element("strong", data.answer));
    container.append(summary);
    if (prediction) {
        const matches = normalize(prediction) === normalize(data.answer);
        const check = matches ? "Prediction matched the result." :
            "You predicted " + prediction + ". The result was " + data.answer + ".";
        container.append(element("p", check, matches ? "feedback matched" : "feedback try-again"));
    }
    for (const [show, filled] of Object.entries(data.seats)) {
        const group = element("div", undefined, "seat-group");
        group.append(element("p", show + " · " + filled + " of 8 seats"));
        const seats = element("div", undefined, "seats");
        seats.setAttribute("aria-hidden", "true");
        for (let i = 0; i < 8; i += 1) {
            seats.append(element("span", String(i + 1), i < filled ? "filled" : "free"));
        }
        group.append(seats);
        container.append(group);
    }
    for (const [heading, output] of data.sections) {
        const section = element("section", undefined, "result-section");
        section.append(element("h3", heading), element("pre", output));
        container.append(section);
    }
    if (Object.keys(data.files).length) {
        const buttons = element("div", undefined, "actions");
        for (const [name, contents] of Object.entries(data.files)) {
            const download = element("button", "Download " + name, "button secondary");
            download.type = "button";
            download.addEventListener("click", () => {
                const url = URL.createObjectURL(new Blob([contents], {type: "text/plain;charset=utf-8"}));
                const anchor = document.createElement("a");
                anchor.href = url;
                anchor.download = name;
                anchor.click();
                setTimeout(() => URL.revokeObjectURL(url), 1000);
            });
            buttons.append(download);
        }
        container.append(buttons);
    }
}

if (form) {
    const status = document.querySelector("#status");
    const output = document.querySelector("#results");
    const runButton = form.querySelector("button[type=submit]");
    const resetButton = form.querySelector("button[type=reset]");
    form.addEventListener("submit", async (event) => {
        event.preventDefault();
        runButton.disabled = true;
        resetButton.disabled = true;
        status.textContent = "Running the chapter example…";
        status.className = "";
        output.replaceChildren();
        const prediction = document.querySelector("#prediction").value.trim();
        try {
            const response = await fetch("/api/run/" + form.dataset.chapter, {
                method: "POST",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify(Object.fromEntries(new FormData(form))),
            });
            const data = await response.json();
            if (!response.ok) throw new Error(data.error || "The example could not finish.");
            showResult(output, data, prediction);
            status.textContent = data.label + " " + data.answer + ".";
            status.className = "sr-only";
        } catch (error) {
            status.className = "feedback error";
            status.textContent = error.message;
        } finally {
            runButton.disabled = false;
            resetButton.disabled = false;
        }
    });
    form.addEventListener("reset", () => {
        status.className = "";
        status.textContent = "Inputs reset. Run the example to try again.";
        output.replaceChildren();
    });
}

if (picker) {
    picker.addEventListener("change", () => {
        for (const panel of document.querySelectorAll("[data-source]")) {
            panel.hidden = panel.dataset.source !== picker.value;
        }
    });
}
