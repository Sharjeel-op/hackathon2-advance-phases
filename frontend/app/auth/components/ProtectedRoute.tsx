'use client';

import { usePathname, useRouter } from 'next/navigation';
import { useEffect, useState } from 'react';

// Simple client-side protection - in a real app, you'd validate the session with an API call
export default function ProtectedRoute({ children }: { children: React.ReactNode }) {
  const router = useRouter();
  const pathname = usePathname();
  const [isAuthenticated, setIsAuthenticated] = useState<boolean | null>(null);

  useEffect(() => {
    // Check for auth token in localStorage (or wherever your app stores it)
    const token = localStorage.getItem('auth-token');
    
    if (!token) {
      // No token found, redirect to login
      router.push('/login');
      setIsAuthenticated(false);
    } else {
      // Token exists, allow access
      setIsAuthenticated(true);
    }
  }, [router]);

  if (isAuthenticated === null) {
    // Still checking authentication status
    return <div>Loading...</div>;
  }

  if (!isAuthenticated) {
    // Redirect handled by useEffect, but returning null as fallback
    return null;
  }

  return <>{children}</>;
}