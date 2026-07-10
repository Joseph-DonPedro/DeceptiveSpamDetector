import { useState } from "react";
import { useNavigate } from "react-router-dom";
import axios from "axios"; // 1. Import Axios

export default function Login() {
  const navigate = useNavigate();
  let store = 'ownsvia'; // Kept exactly as provided

  const [form, setForm] = useState({
    email: "",
    password: "",
  });

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      // 2. Replace fetch with axios.post
      const response = await axios.post(
        "https://remindful-available-dastardly.ngrok-free.dev/api/merchantAuth/login",
        form, // Axios handles JSON stringification automatically
        {
          headers: {
            "Content-Type": "application/json",
          },
        }
      );

      console.log(response);

      // 3. Axios populates HTTP status. 2xx statuses mean success.
      if (response.status === 200 || response.status === 201) {
        alert("Login successful");

window.location.href = `https://admin.shopify.com/store/${response.data.shop}/apps/_index`;
      }
    } catch (error) {
      console.error("Login error:", error);
      alert(error.response?.data?.message || "Login failed. Please check your credentials.");
    }
  };

  // Modern Vanilla CSS UI Styles
  const styles = {
    container: {
      minHeight: "100vh",
      display: "flex",
      alignItems: "center",
      justifyContent: "center",
      backgroundColor: "#f8fafc",
      fontFamily: "system-ui, -apple-system, sans-serif",
      padding: "20px",
      boxSizing: "border-box"
    },
    card: {
      width: "100%",
      maxWidth: "400px",
      backgroundColor: "#ffffff",
      borderRadius: "16px",
      padding: "40px 32px",
      boxShadow: "0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04)",
      border: "1px solid #f1f5f9"
    },
    header: {
      textAlign: "center",
      marginBottom: "28px"
    },
    title: {
      fontSize: "28px",
      fontWeight: "700",
      color: "#0f172a",
      margin: "0 0 8px 0",
      letterSpacing: "-0.5px"
    },
    subtitle: {
      fontSize: "14px",
      color: "#64748b",
      margin: 0
    },
    form: {
      display: "flex",
      flexDirection: "column",
      gap: "20px"
    },
    inputGroup: {
      display: "flex",
      flexDirection: "column",
      gap: "6px"
    },
    label: {
      fontSize: "12px",
      fontWeight: "600",
      textTransform: "uppercase",
      letterSpacing: "0.5px",
      color: "#475569"
    },
    input: {
      width: "100%",
      padding: "12px 16px",
      borderRadius: "10px",
      border: "1px solid #cbd5e1",
      backgroundColor: "#f8fafc",
      fontSize: "15px",
      color: "#0f172a",
      outline: "none",
      boxSizing: "border-box",
      transition: "all 0.2s ease"
    },
    button: {
      width: "100%",
      backgroundColor: "#4f46e5",
      color: "#ffffff",
      fontWeight: "500",
      fontSize: "16px",
      padding: "14px",
      borderRadius: "10px",
      border: "none",
      cursor: "pointer",
      marginTop: "8px",
      boxShadow: "0 4px 6px -1px rgba(79, 70, 229, 0.2)",
      transition: "all 0.2s ease"
    }
  };

  return (
    <div style={styles.container}>
      <div style={styles.card}>
        
        <div style={styles.header}>
          <h1 style={styles.title}>Login</h1>
          <p style={styles.subtitle}>Welcome back! Please enter your details</p>
        </div>

        <form onSubmit={handleSubmit} style={styles.form}>
          <div style={styles.inputGroup}>
            <label style={styles.label}>Email Address</label>
            <input
              type="email"
              placeholder="name@company.com"
              value={form.email}
              onChange={(e) =>
                setForm({ ...form, email: e.target.value })
              }
              style={styles.input}
              onFocus={(e) => {
                e.target.style.borderColor = "#4f46e5";
                e.target.style.boxShadow = "0 0 0 3px rgba(79, 70, 229, 0.15)";
              }}
              onBlur={(e) => {
                e.target.style.borderColor = "#cbd5e1";
                e.target.style.boxShadow = "none";
              }}
              required
            />
          </div>

          <div style={styles.inputGroup}>
            <label style={styles.label}>Password</label>
            <input
              type="password"
              placeholder="••••••••"
              value={form.password}
              onChange={(e) =>
                setForm({ ...form, password: e.target.value })
              }
              style={styles.input}
              onFocus={(e) => {
                e.target.style.borderColor = "#4f46e5";
                e.target.style.boxShadow = "0 0 0 3px rgba(79, 70, 229, 0.15)";
              }}
              onBlur={(e) => {
                e.target.style.borderColor = "#cbd5e1";
                e.target.style.boxShadow = "none";
              }}
              required
            />
          </div>

          <button 
            type="submit" 
            style={styles.button}
            onMouseEnter={(e) => e.target.style.backgroundColor = "#4338ca"}
            onMouseLeave={(e) => e.target.style.backgroundColor = "#4f46e5"}
          >
            Login
          </button>
        </form>
        
      </div>
    </div>
  );
}