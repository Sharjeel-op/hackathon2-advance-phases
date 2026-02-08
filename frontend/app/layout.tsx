import type { Metadata } from 'next';
import './globals.css';
import { cookies } from 'next/headers';
import { AuthProvider } from 'better-auth/react';

export const metadata: Metadata = {
  title: 'Todo App',
  description: 'A simple todo application',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="min-h-screen bg-gray-50">
        <AuthProvider
          fetchConfig={{
            baseUrl: process.env.NEXT_PUBLIC_BETTER_AUTH_URL || 'http://localhost:8000',
            cookiePrefix: 'better-auth'
          }}
          cookies={cookies()}
        >
          {children}
        </AuthProvider>
      </body>
    </html>
  );
}