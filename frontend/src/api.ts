export type Transaction = {
  id: number;
  account_id: string;
  amount: number;
  currency: string;
  description: string;
  created_at: string;
};

export type TransactionsResponse = {
  account_id: string;
  transactions: Transaction[];
};

const getConfig = () => {
  const config = (window as typeof window & { __APP_CONFIG__?: { API_BASE_URL?: string } })
    .__APP_CONFIG__;
  return {
    apiBaseUrl: config?.API_BASE_URL ?? "http://localhost:8000"
  };
};

export async function fetchTransactions(accountId: string): Promise<TransactionsResponse> {
  const { apiBaseUrl } = getConfig();
  const response = await fetch(`${apiBaseUrl}/transactions/${accountId}`);
  if (!response.ok) {
    throw new Error("Failed to fetch transactions");
  }
  return response.json();
}
