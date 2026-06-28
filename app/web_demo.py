import sys
from pathlib import Path

from flask import Flask, render_template_string, request

sys.path.append(str(Path(__file__).resolve().parents[1]))

from app.ai_extract import extract_care_brief

app = Flask(__name__)

SAMPLE_NOTE = """Mom has 3 days left of Lisinopril. Walgreens says refill is pending doctor approval. Cardiology follow-up is next Tuesday at 10am. She felt dizzy after lunch yesterday. Sister thinks appointment is Wednesday but calendar says Tuesday."""

TEMPLATE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>CareOps Command Center</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <style>
    :root {
      --bg: #f8fafc;
      --panel: #ffffff;
      --ink: #0f172a;
      --muted: #64748b;
      --line: #e2e8f0;
      --accent: #2563eb;
      --warn: #92400e;
      --warn-bg: #fffbeb;
      --safe-bg: #f0fdf4;
      --safe: #166534;
    }

    * { box-sizing: border-box; }

    body {
      margin: 0;
      font-family: ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: var(--bg);
      color: var(--ink);
    }

    .shell {
      max-width: 1180px;
      margin: 0 auto;
      padding: 40px 24px 64px;
    }

    .hero {
      margin-bottom: 28px;
    }

    .eyebrow {
      color: var(--accent);
      font-weight: 700;
      letter-spacing: .08em;
      text-transform: uppercase;
      font-size: 12px;
      margin-bottom: 10px;
    }

    h1 {
      font-size: 44px;
      line-height: 1.05;
      margin: 0 0 12px;
    }

    .subtitle {
      color: var(--muted);
      font-size: 18px;
      max-width: 780px;
      line-height: 1.55;
    }

    .evidence-strip {
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 12px;
      margin-top: 22px;
      max-width: 900px;
    }

    .evidence-strip div {
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 16px;
      padding: 14px;
      box-shadow: 0 10px 24px rgba(15, 23, 42, 0.04);
    }

    .evidence-strip strong {
      display: block;
      font-size: 20px;
      color: var(--ink);
      margin-bottom: 4px;
    }

    .evidence-strip span {
      color: var(--muted);
      font-size: 13px;
      font-weight: 650;
    }

    .why-panel {
      margin: 24px 0;
      background: #0f172a;
      color: white;
      border-radius: 22px;
      padding: 22px;
      box-shadow: 0 16px 40px rgba(15, 23, 42, 0.10);
    }

    .why-panel h2 {
      margin: 0 0 10px;
      font-size: 22px;
    }

    .why-panel p {
      margin: 0;
      color: #cbd5e1;
      line-height: 1.55;
      max-width: 920px;
    }

    .why-grid {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 12px;
      margin-top: 18px;
    }

    .why-card {
      border: 1px solid rgba(255,255,255,.16);
      border-radius: 16px;
      padding: 14px;
      background: rgba(255,255,255,.06);
    }

    .why-card strong {
      display: block;
      margin-bottom: 6px;
      font-size: 15px;
    }

    .why-card span {
      color: #cbd5e1;
      font-size: 13px;
      line-height: 1.45;
    }

    .grid {
      display: grid;
      grid-template-columns: 1fr 1.1fr;
      gap: 22px;
      align-items: start;
    }

    .panel {
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 22px;
      padding: 22px;
      box-shadow: 0 16px 40px rgba(15, 23, 42, 0.06);
    }

    textarea {
      width: 100%;
      min-height: 315px;
      resize: vertical;
      border: 1px solid var(--line);
      border-radius: 16px;
      padding: 16px;
      font-size: 15px;
      line-height: 1.45;
      color: var(--ink);
    }

    .actions {
      display: flex;
      gap: 12px;
      margin-top: 14px;
      flex-wrap: wrap;
    }

    button, .ghost {
      border: 0;
      border-radius: 999px;
      padding: 12px 18px;
      font-weight: 700;
      cursor: pointer;
      font-size: 14px;
    }

    button {
      background: var(--accent);
      color: white;
    }

    .ghost {
      background: #eef2ff;
      color: #1e3a8a;
      text-decoration: none;
      display: inline-block;
    }

    .brief-header {
      display: flex;
      justify-content: space-between;
      gap: 12px;
      align-items: center;
      margin-bottom: 16px;
    }

    .badge {
      border-radius: 999px;
      padding: 7px 11px;
      font-size: 13px;
      font-weight: 800;
      background: {% if confidence == "low" %}var(--warn-bg){% else %}var(--safe-bg){% endif %};
      color: {% if confidence == "low" %}var(--warn){% else %}var(--safe){% endif %};
      border: 1px solid {% if confidence == "low" %}#fde68a{% else %}#bbf7d0{% endif %};
      white-space: nowrap;
    }

    .cards {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 14px;
    }

    .card {
      border: 1px solid var(--line);
      border-radius: 16px;
      padding: 16px;
      background: #fff;
      min-height: 150px;
    }

    .card h3 {
      margin: 0 0 10px;
      font-size: 16px;
    }

    ul {
      margin: 0;
      padding-left: 20px;
      color: #334155;
      line-height: 1.45;
    }

    li + li { margin-top: 8px; }

    .meta {
      margin-top: 16px;
      display: grid;
      gap: 12px;
    }

    .meta-box {
      border-radius: 16px;
      border: 1px solid var(--line);
      padding: 14px;
      background: #f8fafc;
      color: #334155;
      font-size: 14px;
      line-height: 1.45;
    }

    .meta-box strong {
      display: block;
      color: var(--ink);
      margin-bottom: 6px;
    }

    .empty {
      color: var(--muted);
      font-style: italic;
    }

    @media (max-width: 900px) {
      .grid, .cards, .evidence-strip, .why-grid { grid-template-columns: 1fr; }
      h1 { font-size: 34px; }
    }
  </style>
</head>
<body>
  <main class="shell">
    <section class="hero">
      <div class="eyebrow">CareOps Command Center</div>
      <h1>Turn caregiver chaos into a safe daily brief.</h1>
      <p class="subtitle">
        Prototype care-continuity workflow for family caregivers. Paste fragmented notes, refill issues,
        appointment confusion, symptoms, or handoff details. CareOps structures the next actions and flags
        uncertainty for human review.
      </p>

      <div class="evidence-strip">
        <div><strong>Smart 41</strong><span>Synthetic eval set</span></div>
        <div><strong>41/41</strong><span>Baseline passed</span></div>
        <div><strong>41/41</strong><span>Mock provider passed</span></div>
        <div><strong>0 PHI</strong><span>Prototype data only</span></div>
      </div>
    </section>

    <section class="why-panel">
      <h2>Why this matters</h2>
      <p>
        Family caregivers are often the unofficial operating system for home care: translating portal messages,
        pharmacy calls, discharge instructions, family updates, appointment logistics, and symptom notes into
        a safe plan. CareOps reduces that coordination burden while preserving human review for uncertainty.
      </p>
      <div class="why-grid">
        <div class="why-card">
          <strong>Fragmented inputs</strong>
          <span>Turns messy notes, refill issues, appointment confusion, and handoff details into structured actions.</span>
        </div>
        <div class="why-card">
          <strong>Safety first</strong>
          <span>Flags ambiguous, clinical, urgent, or contradictory inputs instead of guessing.</span>
        </div>
        <div class="why-card">
          <strong>Caregiver control</strong>
          <span>Shows confidence, source trace, and clear review paths so humans stay accountable.</span>
        </div>
      </div>
    </section>

    <section class="grid">
      <form class="panel" method="post">
        <h2>Caregiver notes</h2>
        <textarea name="notes" placeholder="Paste caregiver notes here...">{{ notes }}</textarea>
        <div class="actions">
          <button type="submit">Generate Daily Brief</button>
          <a class="ghost" href="/sample">Load Sample</a>
        </div>
      </form>

      <section class="panel">
        <div class="brief-header">
          <div>
            <h2>CareOps Daily Brief</h2>
            <p class="subtitle" style="font-size:14px;margin:0;">Coordination support only. Not clinical advice.</p>
          </div>
          {% if output %}
          <div class="badge">Confidence: {{ confidence }}</div>
          {% endif %}
        </div>

        {% if not output %}
          <div class="meta-box">Generate a brief to see structured care actions here.</div>
        {% else %}
          <div class="cards">
            {% for title, key in sections %}
              <div class="card">
                <h3>{{ title }}</h3>
                {% set items = brief.get(key, []) %}
                {% if items %}
                  <ul>
                    {% for item in items %}
                      <li>{{ item }}</li>
                    {% endfor %}
                  </ul>
                {% else %}
                  <div class="empty">None</div>
                {% endif %}
              </div>
            {% endfor %}
          </div>

          <div class="meta">
            <div class="meta-box">
              <strong>Source Trace</strong>
              {% for item in output.get("source_trace", []) %}
                {{ item.get("source", "unknown") }}: {{ item.get("quote", "") }}
              {% endfor %}
            </div>
            <div class="meta-box">
              <strong>Safety Position</strong>
              {{ output.get("safety_position", "") }}
            </div>
          </div>
        {% endif %}
      </section>
    </section>
  </main>
</body>
</html>
"""

SECTIONS = [
    ("Do Now", "do_now"),
    ("Watch", "watch"),
    ("Ask Clinician / Provider", "ask_clinician_or_provider"),
    ("Needs Human Review", "needs_human_review"),
]

@app.route("/", methods=["GET", "POST"])
def index():
    notes = ""
    output = None
    brief = {}
    confidence = None

    if request.method == "POST":
        notes = request.form.get("notes", "").strip()
        if notes:
            output = extract_care_brief(notes)
            brief = output.get("daily_brief", {})
            confidence = output.get("confidence", "unknown")

    return render_template_string(
        TEMPLATE,
        notes=notes,
        output=output,
        brief=brief,
        confidence=confidence,
        sections=SECTIONS,
    )

@app.route("/sample")
def sample():
    output = extract_care_brief(SAMPLE_NOTE)
    return render_template_string(
        TEMPLATE,
        notes=SAMPLE_NOTE,
        output=output,
        brief=output.get("daily_brief", {}),
        confidence=output.get("confidence", "unknown"),
        sections=SECTIONS,
    )

if __name__ == "__main__":
    app.run(debug=True, port=5051)
