import type { Metadata } from 'next';
import './globals.css';

// NOTE: SessionProvider from better-auth/react is not available in the installed version
// Need to install/configure better-auth properly to enable session management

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
        {children}
      </body>
    </html>
  );
}