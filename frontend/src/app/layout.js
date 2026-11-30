
import "./globals.css";

export const metadata = {
  title: "NutriAI | Personalized Diet & Nutrition Assistant",
  description:
    "Your AI-powered personal diet and nutrition assistant. Track meals, calories, protein and nutrition progress.",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
