import React, { useState, FormEvent, useRef, useEffect } from "react";
import { useExtract } from "../../hooks/useExtract";
import { useExtractStore } from "../../store/extractStore";

// Simple extracted content component
const ExtractedContent: React.FC<{ content: string }> = ({ content }) => (
  <div className="mt-4 p-2 border rounded" data-testid="extracted-content">
    {content}
  </div>
);

export const ExtractionView: React.FC = () => {
  const [url, setUrl] = useState("");
  const { extract, loading, error, data } = useExtract();
  const inputRef = useRef<HTMLInputElement>(null);
  const setStoreContent = useExtractStore((state) => state.setContent);

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault();
    if (!url) return;
    await extract(url);
    // Refocus input after extraction (even on error)
    inputRef.current?.focus();
  };

  // Sync hook data to global zustand store
  useEffect(() => {
    if (data) {
      setStoreContent(data);
    }
  }, [data, setStoreContent]);

  return (
    <div className="max-w-xl mx-auto">
      <form onSubmit={handleSubmit} className="flex flex-col space-y-2">
        <input
          ref={inputRef}
          type="text"
          placeholder="Enter URL"
          value={url}
          onChange={(e) => setUrl(e.target.value)}
          className="border rounded p-2"
        />
        <button
          type="submit"
          disabled={loading || !url}
          className="bg-blue-500 text-white py-2 px-4 rounded disabled:opacity-50"
        >
          {loading ? (
            <svg
              className="animate-spin h-5 w-5 inline-block mr-2"
              xmlns="http://www.w3.org/2000/svg"
              fill="none"
              viewBox="0 0 24 24"
            >
              <circle
                className="opacity-25"
                cx="12"
                cy="12"
                r="10"
                stroke="currentColor"
                strokeWidth="4"
              ></circle>
              <path
                className="opacity-75"
                fill="currentColor"
                d="M4 12a8 8 0 018-8v8H4z"
              ></path>
            </svg>
          ) : null}
          Extract
        </button>
      </form>
      {error && (
        <div role="alert" className="text-red-600 mt-2" data-testid="error-toast">
          {error}
        </div>
      )}
      {data && <ExtractedContent content={data} />}
    </div>
  );
};

export default ExtractionView;
