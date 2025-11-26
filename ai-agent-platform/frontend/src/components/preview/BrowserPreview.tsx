'use client';

import React, { useState } from 'react';
import { RefreshCw } from 'lucide-react';
import { Button } from '@/components/ui/button';

interface BrowserPreviewProps {
  projectId: string;
}

export default function BrowserPreview({ projectId }: BrowserPreviewProps) {
  const [refreshKey, setRefreshKey] = useState(0);
  const [url, setUrl] = useState('http://localhost:3000');

  const handleRefresh = () => {
    setRefreshKey((prev) => prev + 1);
  };

  return (
    <div className="flex flex-col h-full bg-background">
      {/* URL Bar */}
      <div className="flex items-center gap-2 p-2 border-b">
        <Button
          size="icon"
          variant="ghost"
          onClick={handleRefresh}
          className="h-8 w-8"
        >
          <RefreshCw className="h-4 w-4" />
        </Button>
        <input
          type="text"
          value={url}
          onChange={(e) => setUrl(e.target.value)}
          className="flex-1 px-3 py-1 text-sm border rounded-md bg-background"
          placeholder="http://localhost:3000"
        />
      </div>

      {/* Preview iframe */}
      <div className="flex-1 relative">
        <iframe
          key={refreshKey}
          src={url}
          className="w-full h-full border-0"
          title="Preview"
          sandbox="allow-scripts allow-same-origin allow-forms allow-popups allow-modals"
        />
      </div>

      {/* Info */}
      <div className="p-2 border-t bg-muted/50 text-xs text-muted-foreground">
        <p>
          Preview: Make sure your dev server is running on the specified URL
        </p>
      </div>
    </div>
  );
}
