import React from 'react';
import ExtractionView from './components/extraction/ExtractionView';

const App: React.FC = () => {
  return (
    <div className="p-4">
      <h1 className="text-2xl font-bold mb-4">Welcome to the Project</h1>
      <p>This is a placeholder front‑end application.</p>
      <ExtractionView />
    </div>
  );
};

export default App;
