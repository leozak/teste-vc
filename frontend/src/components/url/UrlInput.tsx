import React, { useState, ChangeEvent } from 'react';

/**
 * UrlInput component with real‑time validation.
 * - Validates HTTP/HTTPS URLs using a simple regex.
 * - Shows an error message when invalid.
 * - Disables the submit button when the input is invalid.
 */
const UrlInput: React.FC = () => {
  const [url, setUrl] = useState('');
  const [isValid, setIsValid] = useState(false);
  const [touched, setTouched] = useState(false);

  const regex = /^(https?:\/\/)[^\s/$.?#].[^\s]*$/i;

  const handleChange = (e: ChangeEvent<HTMLInputElement>) => {
    const value = e.target.value;
    setUrl(value);
    setTouched(true);
    setIsValid(regex.test(value));
  };

  return (
    <div className="flex flex-col space-y-2">
      <input
        type="text"
        placeholder="Enter URL"
        value={url}
        onChange={handleChange}
        className="border rounded p-2"
        aria-invalid={!isValid && touched}
      />
      {!isValid && touched && (
        <p className="text-red-600" role="alert">
          Please enter a valid HTTP/HTTPS URL
        </p>
      )}
      <button
        type="submit"
        disabled={!isValid}
        className="bg-blue-500 text-white py-2 px-4 rounded disabled:opacity-50"
      >
        Submit
      </button>
    </div>
  );
};

export default UrlInput;
