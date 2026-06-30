import "./SourceList.css"

function SourceList({sources})
{
    return (
        <div className="sources">
            <h4>Sources</h4>

            <ul>
                {sources.map((source, index) => (
                <li key={index}>
                    📄 {source.document}: Pages {source.pages[0]}
                    {source.pages.length > 1 &&
                        ` - ${source.pages[source.pages.length - 1]}`
                    }
                </li>
                ))}
            </ul>
        </div>
    )
}
export default SourceList;