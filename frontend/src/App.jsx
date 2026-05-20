import React from 'react';
import UploadForm from './components/UploadForm';
import SearchDocs from './components/SearchDocs';

function App() {
  return (
    <div style={{ padding: '20px', fontFamily: 'Arial' }}>
      <h1>DocuMind Portal</h1>
      <UploadForm />
      <hr />
      <SearchDocs />
    </div>
  );
}

export default App;

