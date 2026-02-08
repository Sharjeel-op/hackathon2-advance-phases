'use client';

import { useSession } from 'better-auth/react';
import { useRouter, redirect } from 'next/navigation';
import { useEffect } from 'react';

export default function ProtectedRoute({ children }: { children: React.ReactNode }) {
  const { data: session, isPending } = useSession();
  
  if (isPending) {
    // Show loading state while checking session
    return <div>Loading...</div>;
  }
  
  if (!session?.user) {
    // Redirect to login if not authenticated
    redirect('/login');
    return null; // This line won't be reached due to redirect, but added for type safety
  }

  return <>{children}</>;
}