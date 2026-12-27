// ========================================
// GATEWISE APPLICATION
// ========================================


// Select HTML elements easily
const $ = selector => document.querySelector(selector);


// ========================================
// INITIAL DATA
// ========================================

const starter = {

    visitors: [],

    logs: [],

    apartments: [

        {
            number: "A-101",
            block: "Block A",
            resident: "Sarah M.",
            type: "2 bedroom"
        },

        {
            number: "A-102",
            block: "Block A",
            resident: "Daniel K.",
            type: "1 bedroom"
        },

        {
            number: "A-103",
            block: "Block A",
            resident: "Grace P.",
            type: "2 bedroom"
        },

        {
            number: "B-201",
            block: "Block B",
            resident: "Michael T.",
            type: "3 bedroom"
        },

        {
            number: "B-202",
            block: "Block B",
            resident: "Neema J.",
            type: "2 bedroom"
        },

        {
            number: "B-203",
            block: "Block B",
            resident: "Peter R.",
            type: "1 bedroom"
        }

    ]

};


// ========================================
// LOCAL STORAGE
// ========================================

const STORAGE_KEY = "gatewise_demo_v1";


function loadState() {

    try {

        const saved = JSON.parse(
            localStorage.getItem(STORAGE_KEY)
        );

        return saved
            ? { ...starter, ...saved }
            : structuredClone(starter);

    } catch {

        return structuredClone(starter);

    }

}


let state = loadState();


function saveState() {

    localStorage.setItem(
        STORAGE_KEY,
        JSON.stringify(state)
    );

}


// ========================================
// HELPER FUNCTIONS
// ========================================

function escapeHTML(value = "") {

    return String(value).replace(
        /[&<>"']/g,

        char => ({

            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#39;"

        })[char]

    );

}


function makeId(prefix) {

    return prefix + "-" +
        Date.now().toString(36).toUpperCase() +
        "-" +
        Math.random().toString(36).slice(2, 6).toUpperCase();

}


function dateTime(date) {

    return new Date(date).toLocaleString();

}


function todayKey(date = new Date()) {

    return date.toDateString();

}


function toast(message) {

    const element = $("#toast");

    element.textContent = message;

    element.classList.add("show");

    clearTimeout(toast.timer);

    toast.timer = setTimeout(() => {

        element.classList.remove("show");

    }, 2600);

}


// ========================================
// SECURITY LOGS
// ========================================

function logEvent(event, details) {

    const log = {

        id: makeId("LOG"),

        event: event,

        details: details,

        actor: "Admin Demo",

        createdAt: new Date().toISOString()

    };


    state.logs.unshift(log);

    saveState();

}


// ========================================
// NAVIGATION
// ========================================

function navigate(page) {

    document.querySelectorAll(".page").forEach(item => {

        item.classList.toggle(
            "active-page",
            item.id === `page-${page}`
        );

    });


    document.querySelectorAll(".nav-link").forEach(item => {

        item.classList.toggle(
            "active",
            item.dataset.page === page
        );

    });


    const active = $(
        `.nav-link[data-page="${page}"]`
    );


    $("#breadcrumbTitle").textContent =
        active ? active.textContent.trim() : page;


    $("#sidebar").classList.remove("open");

    renderAll();

}


// ========================================
// VISITOR MODAL
// ========================================

function openModal() {

    $("#visitorModal").classList.add("open");

}


function closeModal() {

    $("#visitorModal").classList.remove("open");

    $("#visitorForm").reset();

}


// ========================================
// REGISTER VISITOR
// ========================================

function registerVisitor(formData) {

    const visitor = {

        id: makeId("VIS"),

        name: formData.get("name").trim(),

        phone: formData.get("phone").trim(),

        apartment: formData.get("apartment"),

        purpose: formData.get("purpose"),

        note: formData.get("note").trim(),

        status: "Pending",

        createdAt: new Date().toISOString(),

        passId: null,

        checkedInAt: null,

        checkedOutAt: null

    };


    state.visitors.unshift(visitor);


    logEvent(
        "Visitor registered",
        `${visitor.name} registered for ${visitor.apartment}.`
    );


    saveState();

    renderAll();

    closeModal();

    toast("Visitor record saved successfully.");

}


// ========================================
// UPDATE VISITOR STATUS
// ========================================

function updateStatus(id, nextStatus) {

    const visitor = state.visitors.find(
        item => item.id === id
    );


    if (!visitor) return;


    visitor.status = nextStatus;


    if (nextStatus === "Checked-in") {

        visitor.checkedInAt =
            new Date().toISOString();


        visitor.passId =
            visitor.passId || makeId("PASS");


        logEvent(
            "Visitor checked in",
            `${visitor.name} checked in at ${visitor.apartment}.`
        );

    }


    else if (nextStatus === "Checked-out") {

        visitor.checkedOutAt =
            new Date().toISOString();


        logEvent(
            "Visitor checked out",
            `${visitor.name} checked out from ${visitor.apartment}.`
        );

    }


    else if (nextStatus === "Rejected") {

        logEvent(
            "Access rejected",
            `Access rejected for ${visitor.name}.`
        );

    }


    saveState();

    renderAll();

    toast(`Status updated to ${nextStatus}.`);

}


// ========================================
// STATUS BADGE
// ========================================

function statusBadge(status) {

    const className = status
        .toLowerCase()
        .replaceAll(" ", "-");


    return `
        <span class="status ${className}">
            ${escapeHTML(status)}
        </span>
    `;

}


// ========================================
// RENDER DASHBOARD STATISTICS
// ========================================

function renderStats() {

    const today = state.visitors.filter(visitor => {

        return todayKey(
            new Date(visitor.createdAt)
        ) === todayKey();

    });


    $("#statToday").textContent = today.length;


    $("#statInside").textContent =
        state.visitors.filter(
            visitor => visitor.status === "Checked-in"
        ).length;


    $("#statPending").textContent =
        state.visitors.filter(
            visitor => visitor.status === "Pending"
        ).length;


    $("#statPasses").textContent =
        state.visitors.filter(
            visitor => visitor.passId
        ).length;


    $("#visitorNavCount").textContent =
        state.visitors.filter(
            visitor => visitor.status === "Pending"
        ).length;

}


// ========================================
// VISITOR TABLE ROW
// ========================================

function visitorRow(visitor, compact = false) {

    let actions = "";


    if (visitor.status === "Pending") {

        actions = `
            <button class="small-action"
                    data-action="checkin"
                    data-id="${visitor.id}">
                Check in
            </button>

            <button class="small-action"
                    data-action="reject"
                    data-id="${visitor.id}">
                Reject
            </button>
        `;

    }


    else if (visitor.status === "Checked-in") {

        actions = `
            <button class="small-action"
                    data-action="checkout"
                    data-id="${visitor.id}">
                Check out
            </button>
        `;

    }


    else {

        actions = `
            <button class="small-action"
                    data-action="viewpass"
                    data-id="${visitor.id}">
                Details
            </button>
        `;

    }


    if (compact) {

        return `
            <tr>

                <td>
                    <b>${escapeHTML(visitor.name)}</b>
                </td>

                <td>${escapeHTML(visitor.apartment)}</td>

                <td>
                    ${new Date(visitor.createdAt).toLocaleTimeString()}
                </td>

                <td>${statusBadge(visitor.status)}</td>

                <td>${actions}</td>

            </tr>
        `;

    }


    return `
        <tr>

            <td>
                <b>${escapeHTML(visitor.name)}</b>
            </td>

            <td>${escapeHTML(visitor.phone)}</td>

            <td>${escapeHTML(visitor.apartment)}</td>

            <td>${escapeHTML(visitor.purpose)}</td>

            <td>${dateTime(visitor.createdAt)}</td>

            <td>${statusBadge(visitor.status)}</td>

            <td>
                ${actions}
            </td>

        </tr>
    `;

}


// ========================================
// RENDER VISITORS
// ========================================

function renderVisitors() {

    const search = (
        $("#visitorSearch")?.value || ""
    ).toLowerCase();


    const filter =
        $("#statusFilter")?.value || "all";


    const visitors = state.visitors.filter(visitor => {

        const searchable = [

            visitor.name,
            visitor.phone,
            visitor.apartment,
            visitor.purpose

        ].join(" ").toLowerCase();


        const matchesSearch =
            searchable.includes(search);


        const matchesStatus =
            filter === "all" ||
            visitor.status === filter;


        return matchesSearch && matchesStatus;

    });


    $("#visitorRows").innerHTML =
        visitors.map(visitor => visitorRow(visitor)).join("");


    $("#visitorEmpty").style.display =
        visitors.length ? "none" : "block";


    const recent = state.visitors.slice(0, 5);


    $("#recentVisitors").innerHTML =
        recent.map(visitor => visitorRow(visitor, true)).join("");


    $("#recentEmpty").style.display =
        recent.length ? "none" : "block";

}


// ========================================
// RENDER ACTIVITY
// ========================================

function renderActivity() {

    const logs = state.logs.slice(0, 5);


    $("#recentActivity").innerHTML = logs.map(log => {

        return `

            <div class="activity-item">

                <div class="activity-dot">✓</div>

                <div>

                    <b>${escapeHTML(log.event)}</b>

                    <p>${escapeHTML(log.details)}</p>

                    <time>${dateTime(log.createdAt)}</time>

                </div>

            </div>

        `;

    }).join("");


    $("#activityEmpty").style.display =
        logs.length ? "none" : "block";

}


// ========================================
// GATE PASSES
// ========================================

function renderPasses() {

    const passes = state.visitors.filter(
        visitor => visitor.passId
    );


    $("#passRows").innerHTML = passes.map(visitor => {

        return `

            <tr>

                <td>
                    <b>${escapeHTML(visitor.passId)}</b>
                </td>

                <td>${escapeHTML(visitor.name)}</td>

                <td>${escapeHTML(visitor.apartment)}</td>

                <td>
                    ${dateTime(visitor.checkedInAt)}
                </td>

                <td>
                    ${statusBadge(visitor.status)}
                </td>

                <td>

                    <button class="small-action"
                            data-action="print"
                            data-id="${visitor.id}">
                        Print pass
                    </button>

                </td>

            </tr>

        `;

    }).join("");


    $("#passEmpty").style.display =
        passes.length ? "none" : "block";

}


// ========================================
// PRINT GATE PASS
// ========================================

function printPass(visitor) {

    const printWindow = window.open(
        "",
        "_blank",
        "width=650,height=750"
    );


    if (!printWindow) {

        toast("Please allow pop-ups to print.");

        return;

    }


    printWindow.document.write(`

        <html>

        <head>

            <title>Gate Pass</title>

            <style>

                body {
                    font-family: Arial;
                    padding: 35px;
                    color: #172338;
                }

                .pass {
                    border: 2px solid #263b5a;
                    padding: 28px;
                    max-width: 500px;
                    margin: auto;
                }

                h1 {
                    color: #315fca;
                }

                .code {
                    font-size: 22px;
                    padding: 15px;
                    background: #f1f4fa;
                    text-align: center;
                }

                p {
                    padding: 10px;
                    border-bottom: 1px solid #ddd;
                }

            </style>

        </head>


        <body>

            <div class="pass">

                <h1>GATEWISE.</h1>

                <h3>VISITOR GATE PASS</h3>

                <div class="code">
                    ${escapeHTML(visitor.passId)}
                </div>

                <p>
                    Visitor:
                    ${escapeHTML(visitor.name)}
                </p>

                <p>
                    Apartment:
                    ${escapeHTML(visitor.apartment)}
                </p>

                <p>
                    Purpose:
                    ${escapeHTML(visitor.purpose)}
                </p>

                <p>
                    Phone:
                    ${escapeHTML(visitor.phone)}
                </p>

                <p>
                    Issued:
                    ${dateTime(visitor.checkedInAt)}
                </p>

                <small>
                    Demonstration pass generated by Gatewise.
                </small>

            </div>

            <script>
                window.onload = () => window.print();
            <\/script>

        </body>

        </html>

    `);


    printWindow.document.close();

}


// ========================================
// SECURITY LOGS
// ========================================

function renderLogs() {

    const search = (
        $("#logSearch")?.value || ""
    ).toLowerCase();


    const logs = state.logs.filter(log => {

        return [

            log.event,
            log.details,
            log.actor

        ].join(" ").toLowerCase().includes(search);

    });


    $("#logRows").innerHTML = logs.map(log => {

        return `

            <tr>

                <td>${dateTime(log.createdAt)}</td>

                <td>
                    <b>${escapeHTML(log.event)}</b>
                </td>

                <td>${escapeHTML(log.details)}</td>

                <td>${escapeHTML(log.actor)}</td>

            </tr>

        `;

    }).join("");


    $("#logEmpty").style.display =
        logs.length ? "none" : "block";


    $("#logCount").textContent =
        `${logs.length} events`;

}


// ========================================
// APARTMENTS
// ========================================

function renderApartments() {

    $("#unitGrid").innerHTML =
        state.apartments.map(unit => {

            return `

                <article class="unit-card">

                    <h3>${escapeHTML(unit.number)}</h3>

                    <p>
                        ${escapeHTML(unit.block)}
                        ·
                        ${escapeHTML(unit.type)}
                    </p>

                    <small>Resident</small>

                    <br>

                    <strong>
                        ${escapeHTML(unit.resident)}
                    </strong>

                </article>

            `;

        }).join("");

}


// ========================================
// EXPORT CSV
// ========================================

function exportCSV() {

    const rows = [

        ["Time", "Event", "Details", "Recorded by"],

        ...state.logs.map(log => [

            dateTime(log.createdAt),
            log.event,
            log.details,
            log.actor

        ])

    ];


    const csv = rows.map(row => {

        return row.map(value => {

            return `"${String(value).replaceAll('"', '""')}"`;

        }).join(",");

    }).join("\n");


    const blob = new Blob(
        [csv],
        { type: "text/csv;charset=utf-8" }
    );


    const url = URL.createObjectURL(blob);


    const link = document.createElement("a");

    link.href = url;

    link.download = "gatewise-security-logs.csv";

    link.click();


    URL.revokeObjectURL(url);

    toast("Security logs exported.");

}


// ========================================
// RENDER EVERYTHING
// ========================================

function renderAll() {

    renderStats();

    renderVisitors();

    renderActivity();

    renderPasses();

    renderLogs();

    renderApartments();

}


// ========================================
// EVENT LISTENERS
// ========================================


// Navigation and actions using event delegation
document.addEventListener("click", event => {

    const nav = event.target.closest("[data-page]");

    if (nav) {

        navigate(nav.dataset.page);

    }


    const go = event.target.closest("[data-go]");

    if (go) {

        navigate(go.dataset.go);

    }


    if (event.target.closest("[data-open-register]")) {

        openModal();

    }


    const action = event.target.closest("[data-action]");


    if (action) {

        const visitor = state.visitors.find(
            item => item.id === action.dataset.id
        );


        if (!visitor) return;


        if (action.dataset.action === "checkin") {

            updateStatus(visitor.id, "Checked-in");

        }


        if (action.dataset.action === "checkout") {

            updateStatus(visitor.id, "Checked-out");

        }


        if (action.dataset.action === "reject") {

            updateStatus(visitor.id, "Rejected");

        }


        if (action.dataset.action === "print") {

            printPass(visitor);

        }


        if (action.dataset.action === "viewpass") {

            toast(`${visitor.name} · ${visitor.status}`);

        }

    }

});


// Register visitor form
$("#visitorForm").addEventListener("submit", event => {

    event.preventDefault();

    if (!event.currentTarget.reportValidity()) return;

    registerVisitor(
        new FormData(event.currentTarget)
    );

});


// Close modal
$("#closeModal").addEventListener(
    "click",
    closeModal
);

$("#cancelModal").addEventListener(
    "click",
    closeModal
);


// Search visitors
$("#visitorSearch").addEventListener(
    "input",
    renderVisitors
);


// Filter visitors
$("#statusFilter").addEventListener(
    "change",
    renderVisitors
);


// Search logs
$("#logSearch").addEventListener(
    "input",
    renderLogs
);


// Export logs
$("#exportLogs").addEventListener(
    "click",
    exportCSV
);

$("#exportTop").addEventListener(
    "click",
    exportCSV
);


// Mobile sidebar
$("#mobileMenu").addEventListener("click", () => {

    $("#sidebar").classList.toggle("open");

});


// Clear local demo data
$("#clearData").addEventListener("click", () => {

    if (!confirm("Clear all demo data?")) return;

    state = structuredClone(starter);

    saveState();

    renderAll();

    toast("Demo data cleared.");

});

// ========================================
// TOGGLE THEME
// ========================================

function toggleMode(){
    const body = document.body;
    const toggleModeBtn = document.getElementById('toggleModeBtn');
    if(body.style.backgroundColor === "black"){
        body.style.backgroundColor = "white";
        body.style.color = "black";
        toggleModeBtn.innerText = "🌙 Dark Mode";

        document.querySelectorAll(".page").forEach(item => {
            item.style.backgroundColor = "white";
        });
    }else{
        body.style.backgroundColor = "black";
        body.style.color = "white";
        toggleModeBtn.innerText = "☀ Light Mode";

        document.querySelectorAll(".page").forEach(item => {
            item.style.backgroundColor = "black";
        });
    }
}

// ========================================
// START APPLICATION
// ========================================

renderAll();