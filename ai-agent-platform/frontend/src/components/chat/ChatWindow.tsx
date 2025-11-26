'use client';

import React, { useEffect, useRef } from 'react';
import MessageBubble from './MessageBubble';
import InputArea from './InputArea';
import { useChatStore } from '@/stores/chatStore';
import { chatApi } from '@/lib/api';
import { Loader2 } from 'lucide-react';

interface ChatWindowProps {
  projectId: string;
}

export default function ChatWindow({ projectId }: ChatWindowProps) {
  const { messages, isLoading, addMessage, setLoading } = useChatStore();
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendMessage = async (content: string) => {
    // Add user message
    const userMessage = {
      id: Date.now().toString(),
      role: 'user' as const,
      content,
      created_at: new Date().toISOString(),
    };
    addMessage(userMessage);

    // Call API
    setLoading(true);
    try {
      const response = await chatApi.sendMessage(projectId, content);

      // Add assistant message
      const assistantMessage = {
        id: response.message_id,
        role: 'assistant' as const,
        content: response.content,
        tool_calls: response.tool_calls,
        created_at: new Date().toISOString(),
      };
      addMessage(assistantMessage);
    } catch (error) {
      console.error('Failed to send message:', error);
      // Add error message
      addMessage({
        id: Date.now().toString(),
        role: 'assistant' as const,
        content: 'عذراً، حدث خطأ في الاتصال. يرجى المحاولة مرة أخرى.',
        created_at: new Date().toISOString(),
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-full bg-background">
      {/* Messages Area */}
      <div className="flex-1 overflow-y-auto p-4">
        {messages.length === 0 ? (
          <div className="flex items-center justify-center h-full text-muted-foreground">
            <div className="text-center">
              <h3 className="text-lg font-semibold mb-2">
                مرحباً! أنا E1، مساعدك في بناء التطبيقات
              </h3>
              <p className="text-sm">
                أخبرني ماذا تريد أن تبني، وسأساعدك خطوة بخطوة!
              </p>
            </div>
          </div>
        ) : (
          <>
            {messages.map((message) => (
              <MessageBubble key={message.id} message={message} />
            ))}
            {isLoading && (
              <div className="flex justify-start mb-4">
                <div className="bg-muted rounded-lg px-4 py-3">
                  <Loader2 className="h-5 w-5 animate-spin" />
                </div>
              </div>
            )}
            <div ref={messagesEndRef} />
          </>
        )}
      </div>

      {/* Input Area */}
      <InputArea onSendMessage={handleSendMessage} disabled={isLoading} />
    </div>
  );
}
