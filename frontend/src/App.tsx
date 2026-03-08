import React from 'react';
import UrlInput from './components/url/UrlInput';

const App: React.FC = () => {
  return (
    <div className="p-4">
      <h1 className="text-2xl font-bold mb-4">URL Input Demo</h1>
      <UrlInput />
    </div>
  );
};

export default App;
