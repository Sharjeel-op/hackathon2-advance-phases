'use client';

import { useRouter } from 'next/navigation';
import { useEffect } from 'react';

// NOTE: This is a placeholder implementation until Better Auth is properly configured
// The actual implementation would use useSession from better-auth/react

export default function ProtectedRoute({ children }: { children: React.ReactNode }) {
  // For now, we'll just render the children
  // In a real implementation, this would check authentication status
  // and redirect to login if the user is not authenticated
  
  return <>{children}</>;
}