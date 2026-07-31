// =======================================
// VECTOR Frontend
// =======================================

const API_URL = "http://127.0.0.1:8000/evaluate";

document
    .getElementById("evaluateBtn")
    .addEventListener("click", evaluate);


// =======================================

async function evaluate() {

    const button = document.getElementById("evaluateBtn");

    button.disabled = true;
    button.innerHTML = "Evaluating...";

    // --------------------------

    const payload = {

        question:
            document.getElementById("question").value,

        answer:
            document.getElementById("answer").value,

        rubric:
            document.getElementById("rubric").value,

        course_code:
            document.getElementById("course_code").value,

        syllabus:
            document.getElementById("syllabus").value,

        model_answer:
            document.getElementById("model_answer").value,

        policy_document:
            document.getElementById("policy_document").value,

        teaching_modules:
            document.getElementById("teaching_modules").value,

        course_outcomes:
            document
                .getElementById("course_outcomes")
                .value
                .split("\n")
                .filter(x => x.trim() !== ""),

        program_outcomes:
            document
                .getElementById("program_outcomes")
                .value
                .split("\n")
                .filter(x => x.trim() !== "")
    };

    // --------------------------

    try {

        const response = await fetch(API_URL, {

            method: "POST",

            headers: {

                "Content-Type": "application/json"
            },

            body: JSON.stringify(payload)

        });

        const data = await response.json();

        console.log(data);

        showResult(data);

    }

    catch (err) {

        alert("Backend not running.");

        console.error(err);

    }

    button.disabled = false;
    button.innerHTML = "Evaluate with VECTOR";

}


// =======================================

function showResult(data){

    let div = document.getElementById("result");

    if(!div){

        div=document.createElement("div");

        div.id="result";

        div.className="result";

        document.querySelector(".card").appendChild(div);

    }

    div.style.display="block";

    div.innerHTML=`

<h2>Evaluation Result</h2>

<hr><br>

<h3>Overall Score</h3>

<div class="score">
${data.weighted_score}/10
</div>

<p><b>Grade:</b>
${data.final_evaluation.grade}
</p>

<p>
${data.final_evaluation.summary}
</p>

<br>

<h3>Execution Time</h3>

<p>${data.execution_time_seconds} seconds</p>

<hr><br>

<h3>Correctness</h3>

<p>${data.audit_trail.correctness_score}/10</p>

<h3>Completeness</h3>

<p>${data.audit_trail.completeness_score}/10</p>

<h3>Understanding</h3>

<p>${data.audit_trail.understanding_score}/10</p>

<h3>Examples</h3>

<p>${data.audit_trail.examples_score}/10</p>

<hr><br>

<h3>Policy Analysis</h3>

<pre>

Alignment Score :
${data.audit_trail.policy_analysis.alignment_score}

Covered Topics :

${data.audit_trail.policy_analysis.covered_topics.join("\n")}

Missing Topics :

${data.audit_trail.policy_analysis.missing_topics.join("\n")}

Feedback :

${data.audit_trail.policy_analysis.policy_feedback}

</pre>

<hr><br>

<h3>Bloom Analysis</h3>

<pre>

Remember :
${data.audit_trail.bloom_analysis.remember}

Understand :
${data.audit_trail.bloom_analysis.understand}

Apply :
${data.audit_trail.bloom_analysis.apply}

Analyze :
${data.audit_trail.bloom_analysis.analyze}

Evaluate :
${data.audit_trail.bloom_analysis.evaluate}

Create :
${data.audit_trail.bloom_analysis.create}

</pre>

<hr><br>

<h3>Course Outcome Mapping</h3>

<pre>

${JSON.stringify(
data.audit_trail.outcome_analysis,
null,
4
)}

</pre>

<hr><br>

<h3>Misconceptions</h3>

<pre>

${data.audit_trail.misconceptions.misconceptions.join("\n\n")}

</pre>

`;

}