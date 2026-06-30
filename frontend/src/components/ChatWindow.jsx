import { useState, useRef, useEffect } from "react";

import Message from "./Message";

import "./ChatWindow.css"

function ChatWindow()
{
    const [question, setQuestion] = useState("");
    const [messages, setMessages] = useState([]);
    const [loading, setLoading] = useState(false);
    const messagesEndRef = useRef(null);

    useEffect(() => {
        messagesEndRef.current?.scrollIntoView({
            behavior: "smooth"
        });
    }, [messages, loading]);

    async function handleSend()
    {
        if(!question.trim())
            return;

        const userQuestion = question;
        setMessages(prev => [
            ...prev,
            {
                sender: "user",
                text: userQuestion
            }
        ]);

        setQuestion("");
        setLoading(true);

        try
        {
            const response = await fetch("http://localhost:8000/chat", {
                method: "POST",
                
                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    question: userQuestion
                })
            });

            const data = await response.json();
            if(response.ok)
            {
                setMessages(prev => [
                    ...prev,
                    {
                        sender: "assistant",
                        text: data.answer,
                        sources: data.sources
                    }
                ]);
            }
            else
            {
                setMessages(prev => [
                    ...prev,
                    {
                        sender: "assistant",
                        text: data.detail,
                        sources: []
                    }
                ]);
            }
        }
        catch
        {
            setMessages(prev => [
                ...prev,
                {
                    sender: "assistant",
                    text: "Unable to connect to the backend",
                    sources: []
                }
            ]);
        }

        finally
        {
            setLoading(false);
        }
    }

    
    return(
        <div className="chat-window">
            <h2>Chat</h2>

            <div className="messages">
                {messages.map((message,index) => (
                    <Message
                        key={index}
                        message={message}
                    />
                ))}
                {loading && (
                    <div className="typing-indicator">
                        <p>Thinking</p>
                        <span></span>
                        <span></span>
                        <span></span>
                    </div>
                )}

                <div ref={messagesEndRef}></div>
            </div>

            <div className="chat-input">
                <input
                    type="text"
                    value={question}
                    placeholder="Ask a question..."
                    onChange={(e) => setQuestion(e.target.value)}
                    onKeyDown={(e) => {
                        if(e.key === "Enter")
                        {
                            handleSend();
                        }
                    }}
                    disabled={loading}
                />

                <button 
                    onClick={handleSend}
                    disabled={loading}
                >
                    Send
                </button>
            </div>
        </div>
    );
}
export default ChatWindow;