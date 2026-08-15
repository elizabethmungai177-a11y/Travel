from flask import Flask, render_template_string, request

app = Flask(__name__)

DESTINATIONS = {
    "beach": ["Bali, Indonesia", "Maldives", "Santorini, Greece"],
    "city": ["Paris, France", "Tokyo, Japan", "New York, USA"],
    "nature": ["Banff, Canada", "Queenstown, New Zealand", "Patagonia, Chile"],
    "culture": ["Kyoto, Japan", "Cairo, Egypt", "Rome, Italy"],
    "adventure": ["Interlaken, Switzerland", "Patagonia, Chile", "Reykjavik, Iceland"],
}

def get_recommendation(travel_style, budget, trip_length, season):
    if travel_style == "relaxing":
        if budget == "mid":
            return "Bali, Indonesia"
        return "Maldives"
    if travel_style == "adventure":
        if season == "summer":
            return "Reykjavik, Iceland"
        return "Queenstown, New Zealand"
    if travel_style == "cultural":
        if budget == "budget":
            return "Cairo, Egypt"
        return "Kyoto, Japan"
    if budget == "luxury":
        return "Santorini, Greece"
    if trip_length == "weekend":
        return "Paris, France"
    return "Tokyo, Japan"

HTML = """
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Skyline Trails | Travel Agency</title>
    <style>
      :root {
        --navy: #0f172a;
        --blue: #2563eb;
        --sky: #7dd3fc;
        --gold: #fbbf24;
        --white: #ffffff;
        --text: #1f2937;
        --muted: #64748b;
        --card: #f8fafc;
      }

      * { box-sizing: border-box; }

      body {
        margin: 0;
        font-family: Arial, sans-serif;
        background: linear-gradient(180deg, #eff6ff 0%, #f8fafc 100%);
        color: var(--text);
      }

      a { text-decoration: none; }

      .topbar {
        background: rgba(15, 23, 42, 0.88);
        color: white;
        padding: 16px 5%;
        display: flex;
        justify-content: space-between;
        align-items: center;
        position: sticky;
        top: 0;
        z-index: 10;
        backdrop-filter: blur(6px);
      }

      .brand {
        font-size: 1.5rem;
        font-weight: 700;
        letter-spacing: 0.04em;
      }

      .nav {
        display: flex;
        gap: 24px;
        font-size: 0.95rem;
        color: #dbeafe;
      }

      .nav a { color: inherit; }

      .hero {
        background: linear-gradient(rgba(15, 23, 42, 0.35), rgba(15, 23, 42, 0.35)),
          url('https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=1400&q=80') center/cover no-repeat;
        min-height: 620px;
        display: flex;
        align-items: center;
        justify-content: center;
        padding: 40px 5%;
      }

      .hero-inner {
        max-width: 1200px;
        width: 100%;
        display: grid;
        grid-template-columns: 1.1fr 0.9fr;
        gap: 40px;
        align-items: center;
      }

      .hero-copy {
        color: white;
      }

      .hero-copy h1 {
        font-size: clamp(2.5rem, 5vw, 5rem);
        line-height: 1.1;
        margin: 0 0 18px;
      }

      .hero-copy p {
        font-size: 1.1rem;
        line-height: 1.7;
        max-width: 620px;
        color: #e2e8f0;
      }

      .cta-row {
        display: flex;
        gap: 16px;
        margin-top: 28px;
        flex-wrap: wrap;
      }

      .btn {
        border: none;
        border-radius: 999px;
        padding: 14px 22px;
        font-size: 1rem;
        font-weight: 700;
        cursor: pointer;
        transition: transform 0.2s ease;
      }

      .btn:hover { transform: translateY(-1px); }

      .btn-primary {
        background: var(--gold);
        color: #111827;
      }

      .btn-secondary {
        background: rgba(255,255,255,0.12);
        border: 1px solid rgba(255,255,255,0.4);
        color: white;
      }

      .booking-card {
        background: rgba(255,255,255,0.96);
        border-radius: 24px;
        padding: 24px;
        box-shadow: 0 24px 60px rgba(15, 23, 42, 0.18);
      }

      .booking-card h3 {
        margin: 0 0 20px;
        font-size: 1.45rem;
        color: var(--navy);
      }

      .booking-card form {
        display: grid;
        gap: 16px;
      }

      .booking-card label {
        display: flex;
        flex-direction: column;
        gap: 8px;
        font-size: 0.92rem;
        color: var(--muted);
        font-weight: 700;
      }

      .booking-card select,
      .booking-card input,
      .booking-card button {
        width: 100%;
        border-radius: 12px;
        border: 1px solid #dbeafe;
        padding: 12px 14px;
        font-size: 1rem;
      }

      .booking-card button {
        background: linear-gradient(135deg, var(--blue), #1d4ed8);
        color: white;
        border: none;
        font-weight: 700;
        cursor: pointer;
      }

      .section {
        max-width: 1200px;
        margin: 0 auto;
        padding: 72px 5%;
      }

      .section h2 {
        margin: 0 0 12px;
        font-size: clamp(2rem, 3vw, 2.7rem);
        color: var(--navy);
      }

      .section-subtitle {
        margin: 0 0 28px;
        color: var(--muted);
        font-size: 1.02rem;
      }

      .stats {
        display: grid;
        grid-template-columns: repeat(4, minmax(0, 1fr));
        gap: 20px;
        margin-top: 26px;
      }

      .stat {
        background: white;
        border-radius: 20px;
        padding: 24px;
        box-shadow: 0 18px 35px rgba(148, 163, 184, 0.12);
      }

      .stat strong {
        display: block;
        font-size: 2rem;
        color: var(--navy);
      }

      .stat span {
        color: var(--muted);
      }

      .filters {
        display: flex;
        gap: 12px;
        flex-wrap: wrap;
        margin-bottom: 28px;
      }

      .filter-btn {
        border: 1px solid #cbd5e1;
        background: white;
        color: var(--navy);
        font-weight: 700;
        border-radius: 999px;
        padding: 10px 16px;
        cursor: pointer;
      }

      .filter-btn.active {
        background: var(--navy);
        color: white;
        border-color: var(--navy);
      }

      .destinations {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 24px;
      }

      .destination-card {
        background: white;
        border-radius: 24px;
        overflow: hidden;
        box-shadow: 0 20px 35px rgba(15, 23, 42, 0.08);
        display: none;
      }

      .destination-card.visible { display: block; }

      .destination-card img {
        width: 100%;
        height: 220px;
        object-fit: cover;
      }

      .destination-content {
        padding: 18px 18px 22px;
      }

      .destination-content .meta {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 10px;
        color: var(--muted);
        font-size: 0.82rem;
        font-weight: 700;
      }

      .destination-content h3 {
        margin: 0 0 10px;
        font-size: 1.5rem;
        color: var(--navy);
      }

      .rating {
        color: var(--gold);
        letter-spacing: 0.04em;
      }

      .destination-content p {
        margin: 0 0 16px;
        color: var(--muted);
        line-height: 1.6;
      }

      .price {
        font-size: 1.2rem;
        font-weight: 700;
        color: var(--navy);
      }

      .result-box {
        margin-top: 28px;
        background: linear-gradient(135deg, #dbeafe, #eff6ff);
        border: 1px solid #bfdbfe;
        border-radius: 18px;
        padding: 20px 24px;
      }

      .result-box h3 {
        margin: 0 0 8px;
        color: var(--navy);
      }

      .result-box strong {
        font-size: 1.5rem;
        color: #1d4ed8;
      }

      .footer {
        background: var(--navy);
        color: white;
        text-align: center;
        padding: 24px 20px;
      }

      @media (max-width: 900px) {
        .hero-inner,
        .destinations,
        .stats {
          grid-template-columns: 1fr;
        }

        .nav {
          display: none;
        }
      }
    </style>
  </head>
  <body>
    <header class="topbar">
      <div class="brand">Skyline Trails</div>
      <nav class="nav">
        <a href="#discover">Discover</a>
        <a href="#experiences">Experiences</a>
        <a href="#planner">Planner</a>
        <a href="#contact">Contact</a>
      </nav>
    </header>

    <section class="hero">
      <div class="hero-inner">
        <div class="hero-copy">
          <h1>Travel beyond the usual.</h1>
          <p>
            Discover tailored escapes, calming beach retreats, thrilling adventures,
            and unforgettable city stories designed around your perfect journey.
          </p>
          <div class="cta-row">
            <button class="btn btn-primary">Plan my trip</button>
            <button class="btn btn-secondary">View packages</button>
          </div>
        </div>

        <div class="booking-card">
          <h3>Build your itinerary</h3>
          <form method="POST">
            <label>
              Travel style
              <select name="travel_style">
                <option value="relaxing">Relaxing</option>
                <option value="adventure">Adventure</option>
                <option value="cultural">Cultural</option>
                <option value="food">Food & vibes</option>
              </select>
            </label>

            <label>
              Budget
              <select name="budget">
                <option value="budget">Budget</option>
                <option value="mid">Mid-range</option>
                <option value="luxury">Luxury</option>
              </select>
            </label>

            <label>
              Trip length
              <select name="trip_length">
                <option value="weekend">Weekend</option>
                <option value="week">1 week</option>
                <option value="two_weeks">2 weeks</option>
              </select>
            </label>

            <label>
              Season
              <select name="season">
                <option value="summer">Summer</option>
                <option value="winter">Winter</option>
                <option value="spring">Spring</option>
                <option value="autumn">Autumn</option>
              </select>
            </label>

            <button type="submit">Get recommendation</button>
          </form>
        </div>
      </div>
    </section>

    <section class="section" id="discover">
      <h2>Why travelers choose us</h2>
      <p class="section-subtitle">Handpicked journeys for couples, solo explorers, and families.</p>

      <div class="stats">
        <div class="stat">
          <strong>120+</strong>
          <span>destinations across 40 countries</span>
        </div>
        <div class="stat">
          <strong>4.9/5</strong>
          <span>average guest review score</span>
        </div>
        <div class="stat">
          <strong>24/7</strong>
          <span>travel support and trip help</span>
        </div>
        <div class="stat">
          <strong>8k+</strong>
          <span>happy travelers this year</span>
        </div>
      </div>
    </section>

    <section class="section" id="experiences">
      <h2>Popular escapes</h2>
      <p class="section-subtitle">Filter by vibe and browse ideas for your next getaway.</p>

      <div class="filters" aria-label="Destination filters">
        <button class="filter-btn active" data-filter="all">All</button>
        <button class="filter-btn" data-filter="beach">Beach</button>
        <button class="filter-btn" data-filter="city">City</button>
        <button class="filter-btn" data-filter="nature">Nature</button>
        <button class="filter-btn" data-filter="culture">Culture</button>
      </div>

      <div class="destinations">
        <article class="destination-card visible" data-category="beach">
          <img src="https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=900&q=80" alt="Bali beach">
          <div class="destination-content">
            <div class="meta"><span>Bali, Indonesia</span><span class="rating">★★★★★</span></div>
            <h3>Sunset Escape</h3>
            <p>Oceanfront villas, sunset dinners, and private beach clubs for a relaxed island reset.</p>
            <div class="price">From $899</div>
          </div>
        </article>

        <article class="destination-card visible" data-category="city">
          <img src="https://images.unsplash.com/photo-1499856871958-5b9627545d1a?auto=format&fit=crop&w=900&q=80" alt="Paris cityscape">
          <div class="destination-content">
            <div class="meta"><span>Paris, France</span><span class="rating">★★★★★</span></div>
            <h3>City of Lights</h3>
            <p>Walk through museums, cafés, and charming streets with a curated boutique stay.</p>
            <div class="price">From $1,120</div>
          </div>
        </article>

        <article class="destination-card visible" data-category="nature">
          <img src="https://images.unsplash.com/photo-1501785888041-af3ef285b470?auto=format&fit=crop&w=900&q=80" alt="Mountain lake scenery">
          <div class="destination-content">
            <div class="meta"><span>Banff, Canada</span><span class="rating">★★★★★</span></div>
            <h3>Alpine Trails</h3>
            <p>Mountain views, scenic hikes, and cozy lodges for a peaceful, outdoorsy retreat.</p>
            <div class="price">From $950</div>
          </div>
        </article>

        <article class="destination-card visible" data-category="culture">
          <img src="https://images.unsplash.com/photo-1528164344705-47542687000d?auto=format&fit=crop&w=900&q=80" alt="Kyoto temple">
          <div class="destination-content">
            <div class="meta"><span>Kyoto, Japan</span><span class="rating">★★★★★</span></div>
            <h3>Culture & Calm</h3>
            <p>Traditional temples, tea houses, and lantern-lit streets in one graceful journey.</p>
            <div class="price">From $1,040</div>
          </div>
        </article>

        <article class="destination-card visible" data-category="beach">
          <img src="https://images.unsplash.com/photo-1500375592092-40eb2168fd21?auto=format&fit=crop&w=900&q=80" alt="Maldives beach">
          <div class="destination-content">
            <div class="meta"><span>Maldives</span><span class="rating">★★★★★</span></div>
            <h3>Blue Horizon</h3>
            <p>Crystal waters, overwater villas, and private snorkeling moments only minutes away.</p>
            <div class="price">From $1,380</div>
          </div>
        </article>

        <article class="destination-card visible" data-category="nature">
          <img src="https://images.unsplash.com/photo-1470770841072-f978cf4d019e?auto=format&fit=crop&w=900&q=80" alt="Lake and mountains">
          <div class="destination-content">
            <div class="meta"><span>Queenstown, New Zealand</span><span class="rating">★★★★★</span></div>
            <h3>Adventure Base</h3>
            <p>Snowy peaks, jet boating, and mountain dining that keeps the adrenaline high.</p>
            <div class="price">From $1,280</div>
          </div>
        </article>
      </div>
    </section>

    <section class="section" id="planner">
      <h2>Trip recommendation</h2>
      <p class="section-subtitle">Let your travel style guide the next best destination.</p>

      {% if recommendation %}
        <div class="result-box">
          <h3>Recommended destination</h3>
          <strong>{{ recommendation }}</strong>
        </div>
      {% endif %}
    </section>

    <footer class="footer" id="contact">
      Skyline Trails © 2026 • Your next chapter starts here.
    </footer>

    <script>
      const filterButtons = document.querySelectorAll('.filter-btn');
      const cards = document.querySelectorAll('.destination-card');

      filterButtons.forEach((button) => {
        button.addEventListener('click', () => {
          const selected = button.getAttribute('data-filter');

          filterButtons.forEach((btn) => btn.classList.toggle('active', btn === button));

          cards.forEach((card) => {
            const matches = selected === 'all' || card.dataset.category === selected;
            card.classList.toggle('visible', matches);
          });
        });
      });
    </script>
  </body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def home():
    recommendation = None
    if request.method == 'POST':
        recommendation = get_recommendation(
            request.form.get('travel_style', 'relaxing'),
            request.form.get('budget', 'mid'),
            request.form.get('trip_length', 'week'),
            request.form.get('season', 'summer'),
        )
    return render_template_string(HTML, recommendation=recommendation)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
