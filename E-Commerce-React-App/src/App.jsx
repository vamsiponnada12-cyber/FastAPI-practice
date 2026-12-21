import Navbar from "./components/Navbar";
import AppRoutes from "./routes/AppRoutes";
import { useState } from "react";

function App() {
  const [user, setUser] = useState(null);
return (
  <>
    <Navbar user={user} onLogout={() => setUser(null)} />

<main>
  <AppRoutes setUser={setUser} />
</main>
  </>
);
}

export default App;