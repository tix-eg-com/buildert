'use client';

import React from 'react';
import { useRouter } from 'next/navigation';
import { Button } from '@/components/ui/button';
import { ArrowRight, Code, Zap, Bot } from 'lucide-react';

export default function HomePage() {
  const router = useRouter();

  return (
    <div className="min-h-screen bg-gradient-to-b from-background to-muted">
      {/* Hero Section */}
      <div className="container mx-auto px-4 py-20">
        <div className="text-center max-w-4xl mx-auto">
          <h1 className="text-6xl font-bold mb-6 bg-gradient-to-r from-primary to-blue-600 bg-clip-text text-transparent">
            Build Apps with AI
          </h1>
          <p className="text-xl text-muted-foreground mb-8">
            AI Agent Platform helps you build full-stack applications using AI.
            <br />
            Just describe what you want, and let E1 build it for you.
          </p>
          <Button
            size="lg"
            className="text-lg px-8 py-6"
            onClick={() => router.push('/projects')}
          >
            Get Started
            <ArrowRight className="ml-2 h-5 w-5" />
          </Button>
        </div>

        {/* Features */}
        <div className="grid md:grid-cols-3 gap-8 mt-20">
          <div className="bg-card p-6 rounded-lg border">
            <div className="h-12 w-12 bg-primary/10 rounded-lg flex items-center justify-center mb-4">
              <Bot className="h-6 w-6 text-primary" />
            </div>
            <h3 className="text-xl font-semibold mb-2">AI-Powered Agent</h3>
            <p className="text-muted-foreground">
              E1 understands your requirements and writes clean, production-ready
              code using Claude AI.
            </p>
          </div>

          <div className="bg-card p-6 rounded-lg border">
            <div className="h-12 w-12 bg-primary/10 rounded-lg flex items-center justify-center mb-4">
              <Code className="h-6 w-6 text-primary" />
            </div>
            <h3 className="text-xl font-semibold mb-2">Full-Stack Development</h3>
            <p className="text-muted-foreground">
              Build complete applications with React, TypeScript, FastAPI, and
              MongoDB - all managed by AI.
            </p>
          </div>

          <div className="bg-card p-6 rounded-lg border">
            <div className="h-12 w-12 bg-primary/10 rounded-lg flex items-center justify-center mb-4">
              <Zap className="h-6 w-6 text-primary" />
            </div>
            <h3 className="text-xl font-semibold mb-2">Real-Time Preview</h3>
            <p className="text-muted-foreground">
              See your application come to life in real-time with live code
              editing and preview.
            </p>
          </div>
        </div>

        {/* CTA */}
        <div className="text-center mt-20">
          <h2 className="text-3xl font-bold mb-4">Ready to build something amazing?</h2>
          <p className="text-muted-foreground mb-6">
            Start creating your first AI-powered application today
          </p>
          <Button
            size="lg"
            variant="outline"
            onClick={() => router.push('/projects')}
          >
            View Projects
          </Button>
        </div>
      </div>
    </div>
  );
}
