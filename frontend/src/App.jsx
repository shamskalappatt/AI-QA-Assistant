import { useState } from "react";

import UploadPanel from "./components/UploadPanel";
import ChatWindow from "./components/ChatWindow";

import "./App.css"

function App()
{
  const [uploadedFiles, setUploadedFiles] = useState([]);

  return(
    <div className="app">
      <h1>AI PDF QA Assistant</h1>
      
      <UploadPanel 
        uploadedFiles={uploadedFiles}
        setUploadedFiles={setUploadedFiles}
      />

      <ChatWindow/>
    </div>
  )
};

export default App;