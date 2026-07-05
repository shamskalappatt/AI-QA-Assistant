import { useState, useRef } from "react";

import "./UploadPanel.css"

function UploadPanel({uploadedFiles, setUploadedFiles})
{
    const [selectedFile, setSelectedFile] = useState(null);
    const [message, setMessage] = useState({
        text: "",
        type: ""
    });
    const fileInputRef = useRef(null);

    async function handleUpload()
    {
        if(!selectedFile)
        {
            setMessage("Please select a PDF.");
            return;
        }

        try
        {
            const formData = new FormData();
            formData.append("file", selectedFile);

            const response = await fetch("http://localhost:8000/upload", {
                method: "POST",
                body: formData,
            });

            const data = await response.json();
            
            if(response.ok)
            {
                setMessage({
                    text: data.message,
                    type: "success"
                });

                setUploadedFiles(prev => [
                    ...prev,
                    selectedFile.name
                ]);
                setSelectedFile(null);
                fileInputRef.current.value = "";
            }
            else
            {
                setMessage({
                    text: data.detail,
                    type: "error"
                });
            }
        }
        catch(error) {
            setMessage({
                text: "Unable to connect to the backend.",
                type: "error"
            });
        }
    }

    return (
        <div className="upload-panel">
            <div className="upload-controls">
                <label
                    htmlFor="pdf-upload"
                    className="choose-file"
                >
                    📄 Choose PDF
                </label>

                <input
                    id="pdf-upload"
                    ref={fileInputRef}
                    type="file"
                    accept=".pdf"
                    hidden
                    onChange={(e) => {
                        setSelectedFile(e.target.files[0]);
                        setMessage({
                            text: "",
                            type: ""
                        });
                    }}
                />

                <span className="selected-file">
                    {selectedFile ? `📄 ${selectedFile.name}` : "No file selected"}
                </span>

                <button onClick={handleUpload}>
                    Upload
                </button>
            </div>

            {message.text && (
                <p className={message.type}>
                    {message.text}
                </p>
            )}

            <ul className="uploaded-files">
                {uploadedFiles.map(file => (
                    <li key={file}>{file}</li>
                ))}
            </ul>
        </div>
    )
}
export default UploadPanel;