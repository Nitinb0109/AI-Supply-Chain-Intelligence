import ReactMarkdown from "react-markdown";

export default function AIReport({ report, compact = false }) {
  const containerClass = compact
    ? "bg-slate-800 rounded-xl p-6 h-[260px] overflow-y-auto"
    : "bg-slate-800 rounded-xl p-6 h-[420px] overflow-y-auto";

  if (!report) {
    return (
      <div className={containerClass}>
        <h2 className="text-xl mb-5">
          AI Report
        </h2>
        <p>Loading AI report...</p>
      </div>
    );
  }

  return (
    <div className={containerClass}>
      <h2 className="text-xl mb-5">
        AI Report
      </h2>
      <ReactMarkdown
        components={{
          h1: ({ children }) => (
            <h3 className="text-base font-semibold mb-2">
              {children}
            </h3>
          ),
          p: ({ children }) => (
            <p className="text-sm leading-6 text-slate-200 mb-3">
              {children}
            </p>
          ),
          ol: ({ children }) => (
            <ol className="text-sm leading-6 text-slate-200 list-decimal pl-5 space-y-1">
              {children}
            </ol>
          ),
          li: ({ children }) => (
            <li>{children}</li>
          ),
        }}
      >
        {report}
      </ReactMarkdown>
    </div>
  );
}
