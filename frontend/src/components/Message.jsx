import React from 'react';
import { User, Bot, ExternalLink } from 'lucide-react';

const Message = ({ message }) => {
    const isUser = message.role === 'user';

    return (
        <div className={`flex gap-3 ${isUser ? 'justify-end' : 'justify-start'}`}>
            {!isUser && (
                <div className="flex-shrink-0">
                    <div className="w-8 h-8 rounded-full bg-primary-600 flex items-center justify-center">
                        <Bot className="w-5 h-5 text-white" />
                    </div>
                </div>
            )}

            <div className={`max-w-[70%] ${isUser ? 'order-first' : ''}`}>
                <div
                    className={`rounded-lg px-4 py-3 ${isUser
                            ? 'bg-primary-600 text-white'
                            : 'bg-white border border-gray-200 text-gray-900'
                        }`}
                >
                    <p className="text-sm whitespace-pre-wrap">{message.content}</p>
                </div>

                {!isUser && message.sources && message.sources.length > 0 && (
                    <div className="mt-2 space-y-1">
                        <p className="text-xs text-gray-500 font-medium">Sources:</p>
                        {message.sources.map((source, idx) => (
                            <div
                                key={idx}
                                className="text-xs bg-gray-50 border border-gray-200 rounded px-2 py-1 flex items-center gap-1"
                            >
                                <ExternalLink className="w-3 h-3 text-gray-400" />
                                <span className="text-gray-700">
                                    {source.original_name}
                                    {source.relevance_score && (
                                        <span className="text-gray-500 ml-1">
                                            ({Math.round(source.relevance_score * 100)}% relevant)
                                        </span>
                                    )}
                                </span>
                            </div>
                        ))}
                    </div>
                )}

                {message.timestamp && (
                    <p className="text-xs text-gray-400 mt-1">
                        {new Date(message.timestamp).toLocaleTimeString()}
                    </p>
                )}
            </div>

            {isUser && (
                <div className="flex-shrink-0">
                    <div className="w-8 h-8 rounded-full bg-gray-300 flex items-center justify-center">
                        <User className="w-5 h-5 text-gray-600" />
                    </div>
                </div>
            )}
        </div>
    );
};

export default Message;
