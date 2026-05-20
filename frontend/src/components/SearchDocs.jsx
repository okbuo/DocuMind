import React, { useState } from 'react';
import axios from 'axios';

export default function SearchDocs() {
  const [query, setQuery] = useState('');
  const [results, setResults] = useState([]);

  const handleSearch = async () => {
    const res = await axios.get('http://localhost:8000/search', { params: { q: query } });
    setResults(res.data.results || []);
  };

  return (
    <div>
      <h2>Search Documents</h2>
      <input
        type="text"
        value={query}
        onChange={e => setQuery(e.target.value)}
        placeholder="Keyword..."
      />
      <button onClick={handleSearch}>Search</button>
      <ul>
        {results.map(doc => (
          <li key={doc.id}>{doc.filename}</li>
        ))}
      </ul>
    </div>
  );
}

