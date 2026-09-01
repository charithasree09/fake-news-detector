async function checkNews() {

    // =====================================================
    // GET ELEMENTS
    // =====================================================

    const newsInput =
        document.getElementById("newsInput");

    const button =
        document.getElementById("verifyButton");

    const loading =
        document.getElementById("loading");

    const errorBox =
        document.getElementById("errorBox");

    const verdictSection =
        document.getElementById("verdictSection");

    const scoreSection =
        document.getElementById("scoreSection");

    const counters =
        document.getElementById("counters");

    const statusSection =
        document.getElementById("statusSection");

    const sourcesSection =
        document.getElementById("sourcesSection");


    // =====================================================
    // GET USER NEWS
    // =====================================================

    const news =
        newsInput.value.trim();


    // =====================================================
    // VALIDATION
    // =====================================================

    if (news === "") {

        alert("Please enter a news claim.");

        return;
    }


    // =====================================================
    // RESET PREVIOUS RESULTS
    // =====================================================

    errorBox.style.display = "none";

    verdictSection.classList.add("hidden");

    scoreSection.classList.add("hidden");

    counters.classList.add("hidden");

    statusSection.classList.add("hidden");

    sourcesSection.classList.add("hidden");


    // Clear previous sources

    document.getElementById("sources").innerHTML = "";


    // =====================================================
    // SHOW LOADING
    // =====================================================

    loading.style.display = "block";

    button.disabled = true;

    button.innerText =
        "⏳ Analyzing...";


    try {

        // =================================================
        // SEND NEWS TO FLASK
        // =================================================

        const response = await fetch(
            "/predict",
            {
                method: "POST",

                headers: {
                    "Content-Type":
                        "application/json"
                },

                body: JSON.stringify({
                    news: news
                })
            }
        );


        // =================================================
        // GET JSON RESPONSE
        // =================================================

        const data =
            await response.json();


        // =================================================
        // CHECK SERVER ERROR
        // =================================================

        if (!response.ok || data.error) {

            throw new Error(
                data.error ||
                "Unable to analyze the news."
            );
        }


        // =================================================
        // FINAL VERDICT
        // =================================================

        const verdict =
            document.getElementById(
                "finalVerdict"
            );

        const finalVerdict =
            data.final_verdict ||
            "UNCERTAIN";


        verdict.innerText =
            finalVerdict;


        // =================================================
        // VERDICT MESSAGE
        // =================================================

        document.getElementById(
            "verdictMessage"
        ).innerText =
            data.verdict_message ||
            "There is not enough evidence to determine the truth of this claim.";


        // =================================================
        // VERDICT COLOR
        // =================================================

        if (
            finalVerdict ===
            "LIKELY REAL"
        ) {

            verdict.style.color =
                "#15803d";

        }

        else if (
            finalVerdict ===
            "POSSIBLY REAL"
        ) {

            verdict.style.color =
                "#ca8a04";

        }

        else if (
            finalVerdict ===
            "LIKELY FAKE"
        ) {

            verdict.style.color =
                "#dc2626";

        }

        else if (
            finalVerdict ===
            "SUSPICIOUS"
        ) {

            verdict.style.color =
                "#dc2626";

        }

        else if (
            finalVerdict ===
            "NEEDS VERIFICATION"
        ) {

            verdict.style.color =
                "#ca8a04";

        }

        else {

            verdict.style.color =
                "#475569";
        }


        // =================================================
        // SHOW VERDICT
        // =================================================

        verdictSection.classList.remove(
            "hidden"
        );


        // =================================================
        // EVIDENCE SCORE
        // =================================================

        let score =
            Number(
                data.evidence_score || 0
            );


        if (isNaN(score)) {

            score = 0;
        }


        // Keep score between 0 and 100

        const safeScore =
            Math.max(
                0,
                Math.min(
                    100,
                    score
                )
            );


        document.getElementById(
            "evidenceScore"
        ).innerText =
            safeScore.toFixed(2) + "%";


        // =================================================
        // PROGRESS BAR
        // =================================================

        document.getElementById(
            "progressBar"
        ).style.width =
            safeScore + "%";


        // Show score

        scoreSection.classList.remove(
            "hidden"
        );


        // =================================================
        // EVIDENCE COUNTERS
        // =================================================

        document.getElementById(
            "supportingCount"
        ).innerText =
            data.supporting || 0;


        document.getElementById(
            "relatedCount"
        ).innerText =
            data.related || 0;


        document.getElementById(
            "unclearCount"
        ).innerText =
            data.unclear || 0;


        // Show counters

        counters.classList.remove(
            "hidden"
        );


        // =================================================
        // STATUS
        // =================================================

        document.getElementById(
            "status"
        ).innerText =
            data.status ||
            "ANALYSIS COMPLETE";


        // =================================================
        // SOURCES
        // =================================================

        const sources =
            Array.isArray(data.sources)
                ? data.sources
                : [];


        document.getElementById(
            "sourceCount"
        ).innerText =
            sources.length;


        // Show status

        statusSection.classList.remove(
            "hidden"
        );


        // =================================================
        // DISPLAY SOURCES
        // =================================================

        displaySources(
            sources
        );


        sourcesSection.classList.remove(
            "hidden"
        );


        // =================================================
        // SCROLL TO RESULT
        // =================================================

        verdictSection.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });


    }

    catch (error) {

        console.error(
            "Analysis Error:",
            error
        );


        // Show error

        errorBox.innerText =
            error.message ||
            "Something went wrong while analyzing the news.";


        errorBox.style.display =
            "block";
    }


    finally {

        // =================================================
        // STOP LOADING
        // =================================================

        loading.style.display =
            "none";


        button.disabled =
            false;


        button.innerText =
            "🔍 Verify News";
    }
}



// =========================================================
// DISPLAY SOURCES
// =========================================================

function displaySources(sources) {

    const container =
        document.getElementById(
            "sources"
        );


    container.innerHTML = "";


    // =====================================================
    // NO SOURCES
    // =====================================================

    if (
        !sources ||
        sources.length === 0
    ) {

        container.innerHTML = `
            <div class="source-card">

                <div class="source-title">
                    No sources found
                </div>

                <div class="source-info">
                    No recent web sources were found
                    for this claim.
                </div>

            </div>
        `;

        return;
    }


    // =====================================================
    // DISPLAY EACH SOURCE
    // =====================================================

    sources.forEach(
        (source, index) => {

            // =============================================
            // EVIDENCE CLASS
            // =============================================

            let evidenceClass =
                "evidence-unclear";


            if (
                source.evidence ===
                "SUPPORTING"
            ) {

                evidenceClass =
                    "evidence-supporting";

            }

            else if (
                source.evidence ===
                "RELATED"
            ) {

                evidenceClass =
                    "evidence-related";
            }


            // =============================================
            // CREATE CARD
            // =============================================

            const card =
                document.createElement(
                    "div"
                );


            card.className =
                "source-card";


            // =============================================
            // SOURCE DATA
            // =============================================

            const title =
                source.title ||
                "Untitled source";


            const sourceName =
                source.source ||
                "Unknown source";


            const date =
                source.date ||
                "Date unavailable";


            const similarity =
                source.similarity !== undefined
                    ? source.similarity
                    : 0;


            const reliability =
                source.reliability !== undefined
                    ? source.reliability
                    : 0;


            const evidence =
                source.evidence ||
                "UNCLEAR";


            const link =
                source.link ||
                "#";


            // =============================================
            // SOURCE CARD
            // =============================================

            card.innerHTML = `

                <div class="source-title">

                    ${index + 1}.
                    ${escapeHtml(title)}

                </div>


                <div class="source-info">

                    <strong>Source:</strong>

                    ${escapeHtml(sourceName)}

                </div>


                <div class="source-info">

                    <strong>Date:</strong>

                    ${escapeHtml(date)}

                </div>


                <div class="badges">

                    <span class="badge">

                        Similarity:
                        ${similarity}%

                    </span>


                    <span class="badge">

                        Reliability:
                        ${reliability}

                    </span>


                    <span class="badge ${evidenceClass}">

                        ${escapeHtml(evidence)}

                    </span>

                </div>


                <a
                    class="read-source"
                    href="${escapeAttribute(link)}"
                    target="_blank"
                    rel="noopener noreferrer">

                    Read Source →

                </a>

            `;


            // Add card

            container.appendChild(
                card
            );

        }
    );
}



// =========================================================
// SECURITY
// ESCAPE HTML
// =========================================================

function escapeHtml(text) {

    const div =
        document.createElement(
            "div"
        );


    div.textContent =
        text || "";


    return div.innerHTML;
}



// =========================================================
// SECURITY
// ESCAPE URL ATTRIBUTE
// =========================================================

function escapeAttribute(url) {

    if (!url) {

        return "#";
    }


    return String(url)
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#039;");
}