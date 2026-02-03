import { useEffect, useState } from "react";

import { fetchTransactions, Transaction } from "./api";

const DEFAULT_ACCOUNT = "acc-1000";

export default function App() {
  const [accountId, setAccountId] = useState(DEFAULT_ACCOUNT);
  const [transactions, setTransactions] = useState<Transaction[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    setLoading(true);
    setError(null);
    fetchTransactions(accountId)
      .then((data) => setTransactions(data.transactions))
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
  }, [accountId]);

  return (
    <div style={{ fontFamily: "Inter, system-ui", padding: "2rem" }}>
      <header>
        <h1>Cloud Finance Platform</h1>
        <p>Transaction visibility for platform finance operations.</p>
      </header>

      <section style={{ marginTop: "2rem" }}>
        <label htmlFor="account">Account ID</label>
        <input
          id="account"
          style={{ marginLeft: "1rem", padding: "0.5rem" }}
          value={accountId}
          onChange={(event) => setAccountId(event.target.value)}
        />
      </section>

      <section style={{ marginTop: "2rem" }}>
        {loading && <p>Loading transactions...</p>}
        {error && <p style={{ color: "crimson" }}>{error}</p>}
        {!loading && !error && (
          <table style={{ width: "100%", borderCollapse: "collapse" }}>
            <thead>
              <tr>
                <th style={{ textAlign: "left", paddingBottom: "0.5rem" }}>ID</th>
                <th style={{ textAlign: "left", paddingBottom: "0.5rem" }}>Amount</th>
                <th style={{ textAlign: "left", paddingBottom: "0.5rem" }}>Currency</th>
                <th style={{ textAlign: "left", paddingBottom: "0.5rem" }}>Description</th>
                <th style={{ textAlign: "left", paddingBottom: "0.5rem" }}>Created</th>
              </tr>
            </thead>
            <tbody>
              {transactions.map((tx) => (
                <tr key={tx.id}>
                  <td style={{ padding: "0.5rem 0" }}>{tx.id}</td>
                  <td style={{ padding: "0.5rem 0" }}>{tx.amount}</td>
                  <td style={{ padding: "0.5rem 0" }}>{tx.currency}</td>
                  <td style={{ padding: "0.5rem 0" }}>{tx.description}</td>
                  <td style={{ padding: "0.5rem 0" }}>
                    {new Date(tx.created_at).toLocaleString()}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </section>
    </div>
  );
}
