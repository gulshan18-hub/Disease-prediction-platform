import { Routes, Route, Link } from "react-router-dom";
import HomePage from "./pages/HomePage";
import HistoryPage from "./pages/HistoryPage";
import LoginPage from "./pages/LoginPage";
import SignupPage from "./pages/SignupPage";

function App() {
  return (
    <div className="min-h-screen bg-slate-50 text-slate-900">
      <header className="border-b border-slate-200 bg-white shadow-sm">
        <div className="mx-auto flex max-w-5xl items-center justify-between px-4 py-4">
          <h1 className="text-xl font-semibold">Disease Prediction Demo</h1>
          <nav className="flex gap-4">
            <Link to="/" className="text-slate-600 hover:text-slate-900">Home</Link>
            <Link to="/history" className="text-slate-600 hover:text-slate-900">History</Link>
            <Link to="/login" className="text-slate-600 hover:text-slate-900">Login</Link>
            <Link to="/signup" className="text-slate-600 hover:text-slate-900">Signup</Link>
          </nav>
        </div>
      </header>
      <main className="mx-auto max-w-5xl px-4 py-8">
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="/history" element={<HistoryPage />} />
          <Route path="/login" element={<LoginPage />} />
          <Route path="/signup" element={<SignupPage />} />
        </Routes>
      </main>
    </div>
  );
}

export default App;
