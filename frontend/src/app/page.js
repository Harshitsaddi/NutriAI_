
"use client";

import { useEffect, useState } from "react";
import Link from "next/link";

const navigation = [
  { icon: "⌂", name: "Dashboard", href: "/", active: true },
  { icon: "▦", name: "Food Diary", href: "/food-diary" },

  { icon: "✉", name: "Nutrition Chatbot", href: "/chatbot" },
  { icon: "♙", name: "My Profile", href: "/profile" },
  { icon: "↗", name: "Progress Reports", href: "/reports" },
];

const features = [
  { icon: "📅", title: "Food Diary", description: "Track meals with a daily calendar.", href: "/food-diary" },

  { icon: "💬", title: "Nutrition Chatbot", description: "Get answers to food questions.", href: "/chatbot" },
  { icon: "📊", title: "Progress Reports", description: "Understand your nutrition trends.", href: "/reports" },
];

const goalNames = {
  lose_weight: "Lose Weight",
  maintain_weight: "Maintain Weight",
  gain_weight: "Gain Weight",
};

export default function Home() {
  const [user, setUser] = useState(null);
  const [profile, setProfile] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function loadDashboard() {
      try {
        const savedUser = JSON.parse(
          sessionStorage.getItem("nutriai_user") || "null"
        );

        if (!savedUser?.id) {
          setError("Please log in to view your dashboard.");
          return;
        }

        setUser(savedUser);

        const response = await fetch(
          `http://127.0.0.1:8000/profile/${savedUser.id}`
        );

        const data = await response.json();

        if (!response.ok) {
          throw new Error(
            data.detail || "Could not load your nutrition profile."
          );
        }

        setProfile(data);
      } catch (err) {
        setError(err.message || "Unable to connect to the backend.");
      } finally {
        setLoading(false);
      }
    }

    loadDashboard();
  }, []);

  if (loading) {
    return (
      <main className="app-shell">
        <section className="main-content">
          <h2>Loading your NutriAI dashboard...</h2>
        </section>
      </main>
    );
  }

  if (error) {
    return (
      <main className="app-shell">
        <section className="main-content">
          <h1>Welcome to NutriAI</h1>
          <p>{error}</p>
          <Link href="/login" className="primary-button">
            Go to Login →
          </Link>
          <br /><br />
          <Link href="/profile" className="text-link">
            Open My Profile →
          </Link>
        </section>
      </main>
    );
  }

  const nutrition = [
    {
      name: "Calories",
      target: profile.daily_calorie_target,
      unit: "kcal",
      color: "#6aaf83",
    },
    {
      name: "Protein",
      target: profile.daily_protein_target,
      unit: "g",
      color: "#e5aa65",
    },
    {
      name: "Carbohydrates",
      target: profile.daily_carbs_target,
      unit: "g",
      color: "#7b9ed5",
    },
    {
      name: "Fat",
      target: profile.daily_fat_target,
      unit: "g",
      color: "#bd8bc7",
    },
  ];

  const goal = goalNames[profile.health_goal] || profile.health_goal;

  return (
    <main className="app-shell">
      <aside className="sidebar">
        <Link href="/" className="brand">
          <span className="brand-icon">✳</span>
          <span>Nutri<span className="brand-light">AI</span></span>
        </Link>

        <p className="menu-label">MENU</p>

        <nav className="navigation">
          {navigation.map((item) => (
            <Link
              key={item.name}
              href={item.href}
              className={`nav-item ${item.active ? "nav-active" : ""}`}
            >
              <span className="nav-icon">{item.icon}</span>
              {item.name}
            </Link>
          ))}
        </nav>

        <div className="sidebar-bottom">
          <div className="sidebar-tip">
            <span className="tip-icon">🌱</span>
            <h3>Small steps matter!</h3>
            <p>Build healthy habits one meal at a time.</p>
          </div>

          <div className="user-mini">
            <div className="avatar">
              {user?.full_name?.charAt(0)?.toUpperCase() || "U"}
            </div>
            <div>
              <p className="user-name">{user?.full_name}</p>
              <p className="user-email">{user?.email}</p>
            </div>
          </div>
        </div>
      </aside>

      <section className="main-content">
        <header className="topbar">
          <div>
            <p className="eyebrow">YOUR PERSONAL NUTRITION SPACE</p>
            <h1>Dashboard</h1>
          </div>

          <div className="topbar-right">
            <span className="today-label">📅 Today's Overview</span>
            <div className="avatar top-avatar">
              {user?.full_name?.charAt(0)?.toUpperCase() || "U"}
            </div>
          </div>
        </header>

        <div className="welcome-section">
          <div>
            <p className="welcome-small">WELCOME TO NUTRIAI</p>
            <h2>Hello, {user?.full_name?.split(" ")[0]}! 👋</h2>
            <p>Let's make today a healthier day.</p>
          </div>
          <div className="welcome-decoration">🌿</div>
        </div>

        {/* SAVED HEALTH GOAL */}
        <section className="panel" style={{ marginBottom: "30px" }}>
          <div className="section-heading">
            <div>
              <h2>Your Health Goal 🎯</h2>
              <p>Your goal selected in your nutrition profile</p>
            </div>
            <Link href="/profile" className="text-link">
              View Profile →
            </Link>
          </div>

          <h2 style={{ color: "#52765d", fontSize: "28px" }}>
            {goal}
          </h2>

          <p style={{ color: "#849087", fontSize: "14px" }}>
            Your nutrition recommendations are based on this goal.
          </p>
        </section>

        {/* NUTRITION TARGETS */}
        <section className="section">
          <div className="section-heading">
            <div>
              <h2>Nutrition Overview</h2>
              <p>Your personalized daily nutrition targets</p>
            </div>
            <span className="sample-label">SAVED PROFILE DATA</span>
          </div>

          <div className="nutrition-grid">
            {nutrition.map((item) => (
              <article className="nutrition-card" key={item.name}>
                <div className="card-top">
                  <span>{item.name}</span>
                  <span
                    className="card-dot"
                    style={{ background: item.color }}
                  />
                </div>

                <div className="nutrition-value">
                  {item.target ?? "—"}
                  <span> {item.unit} / day</span>
                </div>

                <div className="progress-track">
                  <div
                    className="progress-fill"
                    style={{
                      width: "0%",
                      background: item.color,
                    }}
                  />
                </div>

                <p className="card-caption">
                  Daily recommended target
                </p>
              </article>
            ))}
          </div>
        </section>

        {/* DAILY MEALS */}
        <div className="dashboard-columns">
          <section className="panel">
            <div className="section-heading">
              <div>
                <h2>Today's Meals</h2>
                <p>Your daily meal summary</p>
              </div>
              <Link href="/food-diary" className="text-link">
                View diary →
              </Link>
            </div>

            <div className="meal-list">
              <p>No meals recorded yet today.</p>
              <Link href="/food-diary" className="text-link">
                Add your first meal →
              </Link>
            </div>
          </section>

          <section className="panel goal-panel">
            <div className="section-heading">
              <div>
                <h2>Daily Goal</h2>
                <p>Your calorie target</p>
              </div>
              <span>🎯</span>
            </div>

            <div className="goal-circle">
              <div>
                <strong>0%</strong>
                <span>Completed</span>
              </div>
            </div>

            <h3>Start your nutrition journey!</h3>
            <p className="goal-description">
              Record your meals to track your daily nutrition progress.
            </p>

            <Link href="/food-diary" className="primary-button">
              Open Food Diary →
            </Link>
          </section>
        </div>

        {/* NUTRIAI FEATURES */}
        <section className="section explore-section">
          <div className="section-heading">
            <div>
              <h2>Explore NutriAI</h2>
              <p>Your nutrition tools in one place</p>
            </div>
          </div>

          <div className="feature-grid">
            {features.map((feature) => (
              <Link
                href={feature.href}
                className="feature-card"
                key={feature.title}
              >
                <span className="feature-icon">{feature.icon}</span>
                <h3>{feature.title}</h3>
                <p>{feature.description}</p>
                <span className="feature-arrow">Explore →</span>
              </Link>
            ))}
          </div>
        </section>

        <footer className="footer">
          NutriAI © 2026 · Your health, your journey 🌿
        </footer>
      </section>
    </main>
  );
}
