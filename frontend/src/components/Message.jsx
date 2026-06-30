import SourceList from "./SourceList";

import "./Message.css"

function Message({message})
{
    return (
        <div
            className={`message 
                ${message.sender === "user"
                    ? "user-message"
                    : "assistant-message"
                }`}
        >
            <h4>
                {message.sender === "user" ? "You:" : "Assistant:"}
            </h4>

            <p>{message.text}</p>

            {
                message.sender === "assistant" && 
                message.sources.length > 0 && (
                    <SourceList
                        sources={message.sources}
                    />
                )
            }
        </div>
    )
}
export default Message;