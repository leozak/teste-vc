// Hook to extract content from a URL via backend API
import { useState } from "react";

interface ExtractResult {
  content: string;
}

export const useExtract = () => {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [data, setData] = useState<string>("");

  const extract = async (url: string) => {
    setLoading(true);
    setError(null);
    try {
      const response = await fetch("/api/extract", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url }),
      });
      if (!response.ok) {
        const err = await response.json();
        throw new Error(err.detail || "Extraction failed");
      }
      const result: ExtractResult = await response.json();
      setData(result.content);
    } catch (e: any) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  };

  return { extract, loading, error, data };
};
