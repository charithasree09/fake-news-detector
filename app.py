from flask import Flask, render_template, request, jsonify

from web_verifier import verify_news
from predict import predict_news


app = Flask(__name__)


# =========================================================
# HOME PAGE
# =========================================================

@app.route("/", methods=["GET"])
def home():

    return render_template("index.html")


# =========================================================
# PREDICT / VERIFY NEWS
# =========================================================

@app.route("/predict", methods=["POST"])
def predict():

    try:

        # =================================================
        # GET USER INPUT
        # =================================================

        data = request.get_json()

        if not data:
            return jsonify({
                "error": "No data received."
            }), 400

        news = data.get("news", "").strip()

        if not news:
            return jsonify({
                "error": "Please enter some news."
            }), 400


        # =================================================
        # MACHINE LEARNING PREDICTION
        # =================================================

        ml_result, ml_confidence = predict_news(news)


        # =================================================
        # REAL-TIME WEB VERIFICATION
        # =================================================

        verification = verify_news(news)


        # =================================================
        # GET WEB INFORMATION
        # =================================================

        supporting = verification.get(
            "supporting",
            0
        )

        related = verification.get(
            "related",
            0
        )

        unclear = verification.get(
            "unclear",
            0
        )

        trusted_supporting = verification.get(
            "trusted_supporting",
            0
        )

        evidence_score = verification.get(
            "evidence_score",
            0
        )

        sources = verification.get(
            "sources",
            []
        )


        # =================================================
        # FINAL VERDICT
        # =================================================

        final_verdict = "UNCERTAIN"

        verdict_message = (
            "There is not enough current evidence "
            "to determine whether this claim is real or fake."
        )


        # =================================================
        # CASE 1: STRONG CURRENT WEB EVIDENCE
        # =================================================

        if (
            trusted_supporting >= 3
            and
            supporting >= 4
            and
            evidence_score >= 35
        ):

            final_verdict = "LIKELY REAL"

            verdict_message = (
                "Multiple reliable current news sources "
                "directly support this claim. The available "
                "web evidence indicates that the claim is "
                "likely real."
            )


        # =================================================
        # CASE 2: GOOD CURRENT WEB EVIDENCE
        # =================================================

        elif (
            supporting >= 3
            and
            evidence_score >= 30
        ):

            final_verdict = "POSSIBLY REAL"

            verdict_message = (
                "Several current news sources support this "
                "claim, but the evidence is not strong "
                "enough for complete confirmation."
            )


        # =================================================
        # CASE 3: NO SUPPORTING WEB EVIDENCE
        # + ML PREDICTS FAKE
        # =================================================

        elif (
            supporting == 0
            and
            ml_result == "FAKE NEWS ❌"
        ):

            final_verdict = "SUSPICIOUS"

            verdict_message = (
                
                "evidence was found in the current news sources."
            )


        # =================================================
        # CASE 4: SOME SUPPORT BUT MIXED EVIDENCE
        # =================================================

        elif (
            supporting > 0
            and
            related > supporting
        ):

            final_verdict = "NEEDS VERIFICATION"

            verdict_message = (
                "Some current sources are related to the "
                "claim, but there is not enough direct evidence "
                "to confirm whether it is real."
            )


        # =================================================
        # CASE 5: ML SAYS FAKE AND WEB EVIDENCE IS WEAK
        # =================================================

        elif (
            ml_result == "FAKE NEWS ❌"
            and
            evidence_score < 30
        ):

            final_verdict = "SUSPICIOUS"

            verdict_message = (
                
                "claim as fake, while the current web evidence "
                "does not provide strong support for the claim."
            )


        # =================================================
        # CASE 6: ML SAYS REAL BUT WEB EVIDENCE IS LIMITED
        # =================================================

        elif (
            ml_result == "REAL NEWS ✅"
            and
            supporting >= 1
        ):

            final_verdict = "NEEDS VERIFICATION"

            verdict_message = (
                "The machine learning model classified this "
                "claim as real and some current sources are "
                "related, but additional verification is "
                "recommended."
            )


        # =================================================
        # RETURN RESULT TO JAVASCRIPT
        # =================================================

        return jsonify({

            # ---------------------------------------------
            # MACHINE LEARNING
            # ---------------------------------------------

            "ml_result": ml_result,

            "ml_confidence": ml_confidence,


            # ---------------------------------------------
            # WEB VERIFICATION
            # ---------------------------------------------

            "status": verification.get(
                "status",
                "UNKNOWN"
            ),

            "message": verification.get(
                "message",
                ""
            ),


            # ---------------------------------------------
            # EVIDENCE COUNTS
            # ---------------------------------------------

            "supporting": supporting,

            "related": related,

            "unclear": unclear,

            "trusted_supporting": trusted_supporting,


            # ---------------------------------------------
            # EVIDENCE SCORE
            # ---------------------------------------------

            "evidence_score": evidence_score,


            # ---------------------------------------------
            # FINAL VERDICT
            # ---------------------------------------------

            "final_verdict": final_verdict,

            "verdict_message": verdict_message,


            # ---------------------------------------------
            # SOURCES
            # ---------------------------------------------

            "sources": sources

        })


    # =====================================================
    # ERROR HANDLING
    # =====================================================

    except Exception as error:

        print(
            "Prediction error:",
            error
        )

        return jsonify({

            "error":
                "Something went wrong while "
                "analyzing the news."

        }), 500


# =========================================================
# RUN FLASK
# =========================================================

if __name__ == "__main__":

    app.run(
        debug=True
    )