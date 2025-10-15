import React, { useState, useRef } from 'react';
import axios from 'axios';

function App() {
  const [inputText, setInputText] = useState('');
  const [uploadedFile, setUploadedFile] = useState(null);
  const [extractedText, setExtractedText] = useState('');
  const [translatedText, setTranslatedText] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [loadingMessage, setLoadingMessage] = useState('');
  const [darkMode, setDarkMode] = useState(false);
  const [dragActive, setDragActive] = useState(false);
  const fileInputRef = useRef(null);

  const API_BASE_URL = process.env.NODE_ENV === 'production' 
    ? '/api' 
    : 'http://localhost:8000';

  const handleFileUpload = (file) => {
    if (file && (file.type.startsWith('image/') || file.type === 'application/pdf')) {
      setUploadedFile(file);
      setInputText(''); // Clear text input when file is uploaded
    } else {
      alert('Please upload an image or PDF file.');
    }
  };

  const handleDrag = (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === 'dragenter' || e.type === 'dragover') {
      setDragActive(true);
    } else if (e.type === 'dragleave') {
      setDragActive(false);
    }
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      handleFileUpload(e.dataTransfer.files[0]);
    }
  };

  const handleFileInputChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      handleFileUpload(e.target.files[0]);
    }
  };

  const translateText = async () => {
    if (!inputText.trim() && !uploadedFile) {
      alert('Please enter text or upload a file.');
      return;
    }

    setIsLoading(true);
    setExtractedText('');
    setTranslatedText('');

    try {
      if (inputText.trim()) {
        // Direct text translation
        setLoadingMessage('Translating text...');
        const response = await axios.post(`${API_BASE_URL}/translate-text`, {
          text: inputText
        });
        setTranslatedText(response.data.translated_text);
      } else if (uploadedFile) {
        // File upload and OCR translation
        setLoadingMessage('Extracting text from file...');
        console.log('Uploading file:', uploadedFile.name, uploadedFile.type);
        
        const formData = new FormData();
        formData.append('file', uploadedFile);

        console.log('Sending request to:', `${API_BASE_URL}/upload`);
        const response = await axios.post(`${API_BASE_URL}/upload`, formData, {
          headers: {
            'Content-Type': 'multipart/form-data',
          },
        });
        
        console.log('Response received:', response.data);
        setExtractedText(response.data.extracted_text);
        setTranslatedText(response.data.translated_text);
      }
    } catch (error) {
      console.error('Translation error:', error);
      if (error.response) {
        console.error('Error response:', error.response.data);
        alert(`Translation failed: ${error.response.data.detail || error.response.statusText}`);
      } else if (error.request) {
        console.error('No response received:', error.request);
        alert('Translation failed: No response from server. Please check if the backend is running.');
      } else {
        console.error('Error setting up request:', error.message);
        alert(`Translation failed: ${error.message}`);
      }
    } finally {
      setIsLoading(false);
      setLoadingMessage('');
    }
  };

  const clearAll = () => {
    setInputText('');
    setUploadedFile(null);
    setExtractedText('');
    setTranslatedText('');
    if (fileInputRef.current) {
      fileInputRef.current.value = '';
    }
  };

  const downloadTranslation = () => {
    if (translatedText) {
      const blob = new Blob([translatedText], { type: 'text/plain' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = 'translation.txt';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    }
  };

  return (
    <div className={`min-h-screen transition-colors duration-300 ${
      darkMode ? 'bg-gray-900 text-white' : 'bg-gray-50 text-gray-900'
    }`}>
      {/* Header */}
      <header className="bg-white shadow-sm border-b">
        <div className="max-w-4xl mx-auto px-4 py-4 flex justify-between items-center">
          <div className="flex items-center space-x-3">
            <span className="text-2xl">🌐</span>
            <h1 className="text-2xl font-bold text-gray-900">
              Nepali & Sinhala → English Translator
            </h1>
          </div>
          <button
            onClick={() => setDarkMode(!darkMode)}
            className="p-2 rounded-lg bg-gray-100 hover:bg-gray-200 transition-colors"
          >
            {darkMode ? '☀️' : '🌙'}
          </button>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-4xl mx-auto px-4 py-8">
        <div className={`bg-white rounded-xl shadow-lg p-8 transition-colors duration-300 ${
          darkMode ? 'bg-gray-800' : 'bg-white'
        }`}>
          {/* Input Section */}
          <div className="space-y-6">
            {/* Text Input */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Enter Text
              </label>
              <textarea
                value={inputText}
                onChange={(e) => setInputText(e.target.value)}
                placeholder="Paste your Nepali or Sinhala text here..."
                className="w-full h-32 p-4 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none"
                disabled={!!uploadedFile}
              />
            </div>

            {/* File Upload */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Or Upload File
              </label>
              <div
                className={`border-2 border-dashed rounded-lg p-8 text-center transition-colors ${
                  dragActive
                    ? 'border-blue-500 bg-blue-50'
                    : 'border-gray-300 hover:border-gray-400'
                } ${uploadedFile ? 'border-green-500 bg-green-50' : ''}`}
                onDragEnter={handleDrag}
                onDragLeave={handleDrag}
                onDragOver={handleDrag}
                onDrop={handleDrop}
              >
                {uploadedFile ? (
                  <div className="space-y-2">
                    <div className="flex items-center justify-center space-x-2 text-green-600">
                      <span>📁</span>
                      <span className="font-medium">{uploadedFile.name}</span>
                    </div>
                    <button
                      onClick={() => {
                        setUploadedFile(null);
                        if (fileInputRef.current) fileInputRef.current.value = '';
                      }}
                      className="text-red-500 hover:text-red-700"
                    >
                      <span>❌</span>
                    </button>
                  </div>
                ) : (
                  <div className="space-y-2">
                    <span className="text-4xl">📤</span>
                    <p className="text-gray-600">
                      Drag & drop an image or PDF here, or{' '}
                      <button
                        onClick={() => fileInputRef.current?.click()}
                        className="text-blue-600 hover:text-blue-800 font-medium"
                      >
                        choose a file
                      </button>
                    </p>
                    <p className="text-sm text-gray-500">
                      Supports: JPG, PNG, PDF
                    </p>
                  </div>
                )}
                <input
                  ref={fileInputRef}
                  type="file"
                  accept="image/*,application/pdf"
                  onChange={handleFileInputChange}
                  className="hidden"
                />
              </div>
            </div>

            {/* Action Buttons */}
            <div className="flex space-x-4">
              <button
                onClick={translateText}
                disabled={isLoading || (!inputText.trim() && !uploadedFile)}
                className="flex-1 bg-blue-600 text-white px-6 py-3 rounded-lg font-medium hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors flex items-center justify-center space-x-2"
              >
                {isLoading ? (
                  <>
                    <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white"></div>
                    <span>{loadingMessage}</span>
                  </>
                ) : (
                  <>
                    <span>🔄</span>
                    <span>Translate Now</span>
                  </>
                )}
              </button>
              <button
                onClick={clearAll}
                className="px-6 py-3 border border-gray-300 text-gray-700 rounded-lg font-medium hover:bg-gray-50 transition-colors"
              >
                Clear All
              </button>
            </div>
          </div>

          {/* Results Section */}
          {(extractedText || translatedText) && (
            <div className="mt-8 space-y-6 animate-fade-in">
              {/* Extracted Text */}
              {extractedText && (
                <div className="animate-slide-up">
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Extracted Text
                  </label>
                  <div className="bg-gray-50 p-4 rounded-lg border">
                    <p className="text-gray-800 whitespace-pre-wrap">{extractedText}</p>
                  </div>
                </div>
              )}

              {/* Translated Text */}
              {translatedText && (
                <div className="animate-slide-up">
                  <div className="flex justify-between items-center mb-2">
                    <label className="block text-sm font-medium text-gray-700">
                      Translated Result
                    </label>
                    <button
                      onClick={downloadTranslation}
                      className="flex items-center space-x-1 text-blue-600 hover:text-blue-800 text-sm font-medium"
                    >
                      <span>💾</span>
                      <span>Download</span>
                    </button>
                  </div>
                  <div className="bg-blue-50 p-4 rounded-lg border border-blue-200">
                    <p className="text-gray-800 whitespace-pre-wrap">{translatedText}</p>
                  </div>
                </div>
              )}
            </div>
          )}
        </div>
      </main>

      {/* Footer */}
      <footer className="mt-16 py-8 text-center text-gray-600">
        <p>Built by Siddharth Singh</p>
      </footer>
    </div>
  );
}

export default App;
