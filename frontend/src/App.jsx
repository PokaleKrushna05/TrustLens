import { useEffect, useState } from "react";
import axios from "axios";

function App() {
  const [message, setMessage] = useState({});

  useEffect(() => {
    axios
      .get("http://127.0.0.1:5000/")
      .then((res) => {
        setMessage(res.data);
      })
      .catch((err) => {
        console.error(err);
      });
  }, []);

  return (
    <div>
      <h1>TrustLens</h1>
      <h2>{message.project}</h2>
      <p>{message.status}</p>
    </div>
  );
}

export default App;